"""AR-ISO Automated Video & Audio QA Verifier using FFprobe & FFmpeg."""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import Any


def _run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace", check=False)


def verify_video(
    video_path: Path,
    expected_width: int | None = None,
    expected_height: int | None = None,
    expected_duration_s: float | None = None,
    expected_fps: float | None = None,
    report_dir: Path | None = None,
) -> dict[str, Any]:
    report: dict[str, Any] = {
        "file": str(video_path),
        "exists": video_path.exists(),
        "passed": False,
        "checks": {},
        "probe": {},
        "black_segments": [],
        "max_volume_db": None,
        "decode_errors": "",
    }
    if not video_path.exists():
        report["checks"]["file_exists"] = False
        return report

    report["checks"]["file_exists"] = True
    report["size_bytes"] = video_path.stat().st_size
    report["size_mb"] = round(report["size_bytes"] / (1024 * 1024), 3)
    report["checks"]["non_empty"] = report["size_bytes"] > 10_000

    # 1. FFprobe metadata
    probe = _run([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration,size,bit_rate",
        "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels",
        "-of", "json", str(video_path),
    ])
    if probe.returncode == 0 and probe.stdout.strip():
        pdata = json.loads(probe.stdout)
        report["probe"] = pdata
        streams = pdata.get("streams", [])
        vstream = next((s for s in streams if s.get("codec_type") == "video"), None)
        astream = next((s for s in streams if s.get("codec_type") == "audio"), None)
        dur = float(pdata.get("format", {}).get("duration", 0.0))
        report["duration_s"] = round(dur, 3)
        report["checks"]["has_video_stream"] = vstream is not None
        report["checks"]["has_audio_stream"] = astream is not None

        if vstream:
            w, h = int(vstream.get("width", 0)), int(vstream.get("height", 0))
            report["width"], report["height"] = w, h
            if expected_width and expected_height:
                report["checks"]["resolution_match"] = (w == expected_width and h == expected_height)
            fr = vstream.get("r_frame_rate", "0/1")
            num, den = (fr.split("/") + ["1"])[:2]
            fps_val = float(num) / max(float(den), 1.0)
            report["fps"] = round(fps_val, 3)
            if expected_fps:
                report["checks"]["fps_match"] = abs(fps_val - expected_fps) < 0.2
        if expected_duration_s:
            report["checks"]["duration_match"] = abs(dur - expected_duration_s) < 0.35
    else:
        report["checks"]["ffprobe_ok"] = False

    # 2. Black frame check
    black = _run([
        "ffmpeg", "-v", "info", "-i", str(video_path),
        "-vf", "blackdetect=d=0.45:pix_th=0.06",
        "-an", "-f", "null", "-",
    ])
    segs = re.findall(r"black_start:([\d\.]+)\s+black_end:([\d\.]+)\s+black_duration:([\d\.]+)", black.stderr)
    report["black_segments"] = [{"start": float(a), "end": float(b), "duration": float(c)} for a, b, c in segs]
    report["checks"]["no_long_black_frames"] = len(report["black_segments"]) == 0

    # 3. Audio peak check
    vol = _run(["ffmpeg", "-i", str(video_path), "-af", "volumedetect", "-vn", "-f", "null", "-"])
    m = re.search(r"max_volume:\s*([-\d\.]+)\s*dB", vol.stderr)
    report["checks"]["audio_measured"] = bool(m) and vol.returncode == 0
    if m:
        max_db = float(m.group(1))
        report["max_volume_db"] = max_db
        report["checks"]["audio_no_clipping"] = max_db <= -0.3
        report["checks"]["audio_audible"] = max_db > -45.0

    # 4. Full decode integrity check
    dec = _run(["ffmpeg", "-v", "error", "-i", str(video_path), "-f", "null", "-"])
    report["decode_errors"] = dec.stderr.strip()
    report["checks"]["clean_decode"] = (dec.returncode == 0 and report["decode_errors"] == "")

    report["passed"] = all(report["checks"].values()) if report["checks"] else False

    if report_dir:
        report_dir.mkdir(parents=True, exist_ok=True)
        (report_dir / "quality_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
        lines = [
            "# AR-ISO Automated Quality Assurance Report",
            "",
            f"- **File:** `{video_path}`",
            f"- **Overall Result:** **{'PASS' if report['passed'] else 'FAIL'}**",
            f"- **Size:** {report.get('size_mb', 0)} MB",
            f"- **Resolution:** {report.get('width', '?')}x{report.get('height', '?')} @ {report.get('fps', '?')} FPS",
            f"- **Duration:** {report.get('duration_s', '?')}s",
            f"- **Audio Peak:** {report.get('max_volume_db', 'N/A')} dB",
            f"- **Black Segments (>0.45s):** {len(report['black_segments'])}",
            "",
            "## Check Results",
            "",
            "| Check | Status |",
            "| --- | --- |",
        ]
        for k, v in report["checks"].items():
            lines.append(f"| `{k}` | {'PASS' if v else 'FAIL'} |")
        if report["decode_errors"]:
            lines.extend(["", "## Decode Errors", "```", report["decode_errors"], "```"])
        (report_dir / "quality_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    return report
