"""AR-ISO v3.0 Pre-Export Visual-First Quality Gate.

Rejects scenes/videos that violate mandatory rules:
  1. Neon colors or glow effects (hex blacklist + box/text-shadow 0 0 glow)
  2. Text-only scenes (must contain SVG/visual elements)
  3. Over 8 on-screen words per headline (subtitles excluded)
  4. Missing layer declarations (`data-layer="bg|subject|detail"`)
  5. Static interval > 1 second (via OpenCV mean frame difference at 1 fps)
  6. Reported DOM overflow, audio clipping, black frames, bad decode
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

from bs4 import BeautifulSoup
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "core"))
from qa_verifier import verify_video  # noqa: E402

NEON_PATTERNS = [
    r"#00e5ff", r"#00f0ff", r"#00ffff", r"#a3e635", r"#39ff14",
    r"#ec4899", r"#f472b6", r"#ff00ff", r"#a78bfa", r"#7c3aed", r"#8b5cf6",
    r"text-shadow\s*:\s*0\s+0", r"box-shadow\s*:\s*0\s+0\s+\d+px",
]


def check_palettes_json(palette_path: Path | None = None) -> dict[str, Any]:
    """Ensure every palette definition stays free of forbidden neon hex colors."""
    p = palette_path or (ROOT / "assets" / "vendor" / "ariso_palettes.json")
    data = json.loads(p.read_text(encoding="utf-8"))
    forbidden = {h.lower() for h in data.get("forbidden_hex", [])}
    hits = []
    for name, colors in data.get("palettes", {}).items():
        for k, v in colors.items():
            if isinstance(v, str) and v.lower() in forbidden:
                hits.append(f"{name}.{k}={v}")
    return {"palettes_ok": len(hits) == 0, "palette_count": len(data.get("palettes", {})), "neon_hits": hits}


def check_html_rules(html_path: Path) -> dict[str, Any]:
    txt = html_path.read_text(encoding="utf-8")
    low = txt.lower()
    issues: list[str] = []

    # 1. Neon / glow ban
    neon_hits = []
    for pat in NEON_PATTERNS:
        if re.search(pat, low):
            neon_hits.append(pat)
    if neon_hits:
        issues.append(f"NEON_OR_GLOW_FORBIDDEN: {neon_hits}")

    doc = BeautifulSoup(txt, "html.parser")
    scenes = doc.select(".clip")
    if not scenes:
        issues.append("NO_SCENES")
    shared_bg = doc.select_one('#stage > [data-layer="bg"]')
    scene_reports = []
    for idx, scene in enumerate(scenes, 1):
        visual = scene.select_one("svg, canvas, img, video")
        if visual is None:
            issues.append(f"TEXT_ONLY_SCENE: scene #{idx}")
        layers = {el["data-layer"] for el in scene.select("[data-layer]")}
        if shared_bg is not None and not shared_bg.has_attr("hidden"):
            layers.add("bg")
        missing = {"bg", "subject", "detail"} - layers
        if missing:
            issues.append(f"INSUFFICIENT_LAYERS: scene #{idx} missing {sorted(missing)}")
        counts = []
        for node in scene.select('h1,h2,[data-onscreen="1"]'):
            count = len(node.get_text(" ", strip=True).split())
            counts.append(count)
            if count > 8:
                issues.append(f"TOO_MANY_WORDS: scene #{idx} headline has {count} words")
        scene_reports.append(dict(scene=idx, has_visual=visual is not None,
                                  layers=sorted(layers), on_screen_words=max(counts, default=0)))

    return {"html_ok": len(issues) == 0, "neon_hits": neon_hits, "scenes": scene_reports, "issues": issues}


def check_video_motion(mp4_path: Path, static_threshold: float = 0.25) -> dict[str, Any]:
    """Sample 1 frame per second and flag any consecutive 1s interval that appears static."""
    cap = cv2.VideoCapture(str(mp4_path))
    if not cap.isOpened():
        return {"motion_ok": False, "static_seconds": [], "error": "Cannot open video"}
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    step = max(1, int(round(fps)))

    prev = None
    diffs = []
    static_secs = []
    sec_idx = 0
    for fi in range(0, total, step):
        cap.set(cv2.CAP_PROP_POS_FRAMES, fi)
        ok, frame = cap.read()
        if not ok:
            break
        gray = cv2.cvtColor(cv2.resize(frame, (160, 90)), cv2.COLOR_BGR2GRAY).astype(np.float32)
        if prev is not None:
            mad = float(np.mean(np.abs(gray - prev)))
            diffs.append({"sec": sec_idx, "mad": round(mad, 3)})
            if mad < static_threshold:
                static_secs.append(sec_idx)
        prev = gray
        sec_idx += 1
    cap.release()
    return {"motion_ok": len(static_secs) == 0, "static_seconds": static_secs, "diffs": diffs}


def run_quality_gate(
    html_path: Path,
    mp4_path: Path,
    width: int | None = None,
    height: int | None = None,
    duration_s: float | None = None,
    fps: int | None = None,
    report_dir: Path | None = None,
    overflow_warnings: list | None = None,
) -> dict[str, Any]:
    html_check = check_html_rules(html_path)
    motion_check = check_video_motion(mp4_path)
    qa = verify_video(mp4_path, width, height, duration_s, fps, report_dir=report_dir)

    all_issues = list(html_check["issues"])
    if overflow_warnings:
        all_issues.append(f"DOM_OVERFLOW: {len(overflow_warnings)} samples")
    if not motion_check["motion_ok"]:
        all_issues.append(f"STATIC_INTERVALS: seconds={motion_check['static_seconds']}")
    for k, v in qa.get("checks", {}).items():
        if not v:
            all_issues.append(f"QA_FAIL: {k}")

    result = {
        "passed": len(all_issues) == 0,
        "html_check": html_check,
        "motion_check": {"motion_ok": motion_check["motion_ok"], "static_seconds": motion_check["static_seconds"]},
        "qa_passed": qa["passed"],
        "checks": qa["checks"],
        "overflow_warnings": overflow_warnings or [],
        "max_volume_db": qa.get("max_volume_db"),
        "size_mb": qa.get("size_mb"),
        "issues": all_issues,
    }
    if report_dir:
        report_dir.mkdir(parents=True, exist_ok=True)
        (report_dir / "quality_gate.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    return result


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description="AR-ISO v3.0 Quality Gate")
    p.add_argument("html")
    p.add_argument("--mp4", default=None)
    for key in ("width", "height", "fps", "duration"):
        p.add_argument("--" + key, type=float if key == "duration" else int)
    args = p.parse_args()
    if bool(args.width) != bool(args.height):
        p.error("Supply both --width and --height")
    if args.mp4:
        report = run_quality_gate(Path(args.html), Path(args.mp4), args.width,
                                  args.height, args.duration, args.fps)
    else:
        report = check_html_rules(Path(args.html))
    print(json.dumps(report, indent=2))
    sys.exit(0 if report.get("passed", report.get("html_ok")) else 1)
