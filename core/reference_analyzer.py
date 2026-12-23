"""AR-ISP Honest Reference Video Style Analyzer.

Analyzes local video files (via FFprobe/FFmpeg/OpenCV) or YouTube metadata (via yt-dlp)
and converts observations into an AR-ISP 2D motion-graphics production spec.
Never fabricates visual contents when only title/metadata is accessible.
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Any


def analyze_reference(source: str, output_json: Path | None = None) -> dict[str, Any]:
    spec: dict[str, Any] = {
        "source": source,
        "source_type": "unknown",
        "full_visual_access": False,
        "metadata": {},
        "recommended_mode": "saas-ui",
        "editing_rhythm": {},
        "notes": [],
    }

    p = Path(source)
    if p.exists() and p.is_file():
        spec["source_type"] = "local_video"
        spec["full_visual_access"] = True
        probe = subprocess.run(
            [
                "ffprobe", "-v", "error",
                "-show_entries", "format=duration:stream=width,height,r_frame_rate,codec_name",
                "-of", "json", str(p),
            ],
            capture_output=True, text=True, check=False,
        )
        if probe.returncode == 0 and probe.stdout.strip():
            data = json.loads(probe.stdout)
            spec["metadata"] = data
            dur = float(data.get("format", {}).get("duration", 0.0))
            spec["editing_rhythm"]["duration_s"] = round(dur, 2)
        # Estimate scene cuts safely with ffmpeg scene filter
        sc = subprocess.run(
            ["ffmpeg", "-i", str(p), "-vf", "select='gt(scene,0.32)',showinfo", "-f", "null", "-"],
            capture_output=True, text=True, check=False,
        )
        cuts = sc.stderr.count("pts_time:")
        spec["editing_rhythm"]["detected_scene_cuts"] = cuts
        spec["notes"].append("Analyzed local video metadata and scene-cut rhythm directly. Recreate with original assets only.")
    elif source.startswith("http"):
        spec["source_type"] = "remote_url_metadata_only"
        spec["full_visual_access"] = False
        r = subprocess.run(
            ["yt-dlp", "--dump-single-json", "--skip-download", source],
            capture_output=True, text=True, check=False,
        )
        if r.returncode == 0 and r.stdout.strip():
            meta = json.loads(r.stdout)
            spec["metadata"] = {
                "title": meta.get("title"),
                "channel": meta.get("channel"),
                "duration": meta.get("duration"),
                "description_excerpt": (meta.get("description") or "")[:320],
            }
            title_l = (meta.get("title") or "").lower()
            if any(k in title_l for k in ("bangla", "bengali", "বাংলা")):
                spec["recommended_mode"] = "bangla-explainer"
            elif any(k in title_l for k in ("documentary", "cartoon", "history", "story")):
                spec["recommended_mode"] = "vector-documentary"
            elif any(k in title_l for k in ("ai", "tech", "neural", "data", "cyber")):
                spec["recommended_mode"] = "dark-tech"
            else:
                spec["recommended_mode"] = "saas-ui"
        spec["notes"].append(
            "Only metadata was retrieved (not full frame-by-frame video content). "
            "Supply a local video file or keyframes for exact cut-rhythm and color analysis."
        )
    else:
        spec["notes"].append("Reference not found locally and not a valid URL.")

    if output_json:
        output_json.parent.mkdir(parents=True, exist_ok=True)
        output_json.write_text(json.dumps(spec, indent=2, ensure_ascii=False), encoding="utf-8")
    return spec


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description="AR-ISP Reference Video Style Analyzer")
    p.add_argument("source", help="Local video file path or remote URL")
    p.add_argument("--out", default=None, help="Optional JSON output path")
    args = p.parse_args()
    print(json.dumps(analyze_reference(args.source, Path(args.out) if args.out else None), indent=2, ensure_ascii=False))
