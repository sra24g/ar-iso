"""AR-ISP v3.0 Pre-Export Visual-First Quality Gate.

Rejects scenes/videos that violate mandatory rules:
  1. Neon colors or glow effects (hex blacklist + box/text-shadow 0 0 glow)
  2. Text-only scenes (must contain SVG/visual elements)
  3. Over 8 on-screen words per scene (subtitles excluded)
  4. Fewer than 3 moving layers (`data-layer="bg|subject|detail"`)
  5. Static interval > 1 second (via OpenCV mean frame difference at 1 fps)
  6. Missing subtitles during speech, clipping, black frames, bad decode
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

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
    p = palette_path or (ROOT / "assets" / "vendor" / "arisp_palettes.json")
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

    # 2. Scene checks (visual presence, layers, on-screen words)
    scene_blocks = re.findall(r'<div[^>]*class=["\'][^"\']*\bclip\b[^"\']*["\'][^>]*>(.*?)</div>\s*</div>\s*</div>', txt, flags=re.S)
    if not scene_blocks:
        # fallback: split on class="clip"
        parts = re.split(r'(?=<div[^>]*class=["\'][^"\']*\bclip\b)', txt)[1:]
        scene_blocks = parts

    scene_reports = []
    for idx, blk in enumerate(scene_blocks):
        has_visual = bool(re.search(r"<svg\b|<canvas\b|<img\b", blk, flags=re.I))
        if not has_visual:
            issues.append(f"TEXT_ONLY_SCENE: scene #{idx + 1} has no <svg>/<canvas>/<img>")

        layers = set(re.findall(r'data-layer=["\'](bg|subject|detail)["\']', blk))
        if len(layers) < 3:
            issues.append(f"INSUFFICIENT_LAYERS: scene #{idx + 1} has {len(layers)}/3 data-layer markers ({sorted(layers)})")

        # Count explicit on-screen words inside data-onscreen="1" or visible headline tags
        os_texts = re.findall(r'data-onscreen=["\']1["\'][^>]*>(.*?)</', blk, flags=re.S)
        clean_words = []
        for t in os_texts:
            stripped = re.sub(r"<[^>]+>", " ", t).strip()
            clean_words.extend(w for w in stripped.split() if w)
        if len(clean_words) > 8:
            issues.append(f"TOO_MANY_WORDS: scene #{idx + 1} has {len(clean_words)} on-screen words (>8): {' '.join(clean_words)}")

        scene_reports.append({"scene": idx + 1, "has_visual": has_visual, "layers": sorted(layers), "on_screen_words": len(clean_words)})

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
    width: int,
    height: int,
    duration_s: float,
    fps: int = 30,
    report_dir: Path | None = None,
) -> dict[str, Any]:
    html_check = check_html_rules(html_path)
    motion_check = check_video_motion(mp4_path)
    qa = verify_video(mp4_path, width, height, duration_s, fps, report_dir=report_dir)

    all_issues = list(html_check["issues"])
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
    p = argparse.ArgumentParser(description="AR-ISP v3.0 Quality Gate")
    p.add_argument("html")
    p.add_argument("--mp4", default=None)
    args = p.parse_args()
    if args.mp4:
        print(json.dumps(run_quality_gate(Path(args.html), Path(args.mp4), 1920, 1080, 15.0, 30), indent=2))
    else:
        print(json.dumps(check_html_rules(Path(args.html)), indent=2))
