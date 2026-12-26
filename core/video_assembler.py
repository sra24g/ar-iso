"""AR-ISO FFmpeg Video Assembly & Export Preset Helper."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRESETS_PATH = ROOT / ".agents" / "skills" / "ar-iso" / "presets" / "export_presets.json"


def load_presets() -> dict:
    return json.loads(PRESETS_PATH.read_text(encoding="utf-8"))["presets"]


def export_with_preset(input_video: Path, output_video: Path, preset_key: str = "landscape_1080p", fps: int = 24) -> Path:
    presets = load_presets()
    p = presets[preset_key]
    w, h = p["width"], p["height"]
    output_video.parent.mkdir(parents=True, exist_ok=True)

    vf = (
        f"scale={w}:{h}:force_original_aspect_ratio=increase,"
        f"crop={w}:{h},format={p['pixel_format']}"
    )
    cmd = [
        "ffmpeg", "-y", "-i", str(input_video),
        "-vf", vf, "-r", str(fps),
        "-c:v", p["video_codec"], "-preset", p["preset"], "-crf", str(p["crf"]),
        "-maxrate", p["maxrate"], "-bufsize", p["bufsize"],
        "-c:a", p["audio_codec"], "-b:a", p["audio_bitrate"], "-ar", str(p["sample_rate"]),
        "-movflags", "+faststart", str(output_video),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg preset export failed: {res.stderr[-600:]}")
    return output_video
