"""AR-ISO Subtitle Sync & Audio-Driven Scene Timing Engine.

Supports faster-whisper word-timestamp JSON output from colab/ar_iso_motion_graphics.ipynb:
  {
    "language": "bn",
    "words": [{"word": "বাংলাদেশের", "start": 0.2, "end": 0.8}, ...],
    "segments": [{"start": 0.2, "end": 3.5, "text": "..."}]
  }

Computes:
  1. Grouped caption lines (max_words_per_line words, ideal for 16:9 or 9:16 safe zones)
  2. Per-word active highlight windows
  3. Audio-driven scene cut timings mapped cleanly onto the 3 template scenes
"""
from __future__ import annotations

import json
import math
import subprocess
from pathlib import Path
from typing import Any


def get_audio_duration(audio_path: Path) -> float | None:
    if not audio_path.exists():
        return None
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(audio_path)],
        capture_output=True, text=True, check=False,
    )
    if res.returncode != 0 or not res.stdout.strip():
        return None
    try:
        return round(float(json.loads(res.stdout).get("format", {}).get("duration", 0.0)), 3)
    except Exception:
        return None


def load_transcript(transcript_path: str | Path) -> dict[str, Any]:
    p = Path(transcript_path)
    data = json.loads(p.read_text(encoding="utf-8"))
    words = data.get("words") or []
    # Fallback: synthesize approximate word timings from segments if words[] is absent
    if not words and data.get("segments"):
        for seg in data["segments"]:
            toks = str(seg.get("text", "")).strip().split()
            if not toks:
                continue
            s0 = float(seg.get("start", 0.0))
            s1 = max(s0 + 0.2, float(seg.get("end", s0 + 1.0)))
            step = (s1 - s0) / len(toks)
            for idx, tok in enumerate(toks):
                words.append({"word": tok, "start": round(s0 + idx * step, 3), "end": round(s0 + (idx + 1) * step, 3)})
    return {
        "language": data.get("language", "en"),
        "words": [
            {"word": str(w["word"]).strip(), "start": round(float(w["start"]), 3), "end": round(float(w["end"]), 3)}
            for w in words if str(w.get("word", "")).strip()
        ],
        "segments": data.get("segments") or [],
    }


def group_captions(words: list[dict[str, Any]], max_words: int = 6) -> list[dict[str, Any]]:
    """Group word timestamps into readable caption phrases while keeping per-word timings."""
    groups: list[dict[str, Any]] = []
    buf: list[dict[str, Any]] = []
    for w in words:
        if buf and (w["start"] - buf[-1]["end"] > 0.42 or
                    sum(len(v["word"]) + 1 for v in buf) + len(w["word"]) > (30 if max_words <= 4 else 48)):
            groups.append({"start": buf[0]["start"], "end": buf[-1]["end"], "words": buf})
            buf = []
        buf.append(w)
        ends_sentence = w["word"].endswith((".", "!", "?", "।", "—"))
        if len(buf) >= max_words or ends_sentence:
            groups.append({"start": buf[0]["start"], "end": buf[-1]["end"], "words": buf})
            buf = []
    if buf:
        groups.append({"start": buf[0]["start"], "end": buf[-1]["end"], "words": buf})
    return groups


def compute_scene_timings(
    duration_s: float,
    num_scenes: int = 3,
    transcript: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Time scenes from audio/transcript natural breaks or balanced fractions."""
    if num_scenes < 1:
        return []
    cuts = [0.0]
    segs = (transcript or {}).get("segments") or []
    words = (transcript or {}).get("words") or []

    boundaries = [float(s["start"]) for s in segs[1:]]
    boundaries.extend(w["start"] for prev, w in zip(words, words[1:])
                      if w["start"] - prev["end"] >= 0.12 or prev["word"].endswith(("।", ".", "!", "?")))
    span = duration_s / num_scenes
    for i in range(1, num_scenes):
        target = span * i
        candidates = [t for t in boundaries if abs(t-target) <= span * 0.24]
        cuts.append(round(min(candidates, key=lambda t: abs(t-target), default=target), 3))
    cuts.append(round(duration_s, 3))

    # Default varied transitions across cuts: slide -> wipe -> zoom
    trans_cycle = ["none", "slide", "wipe", "zoom"]
    scenes = []
    for i in range(num_scenes):
        scenes.append({
            "index": i,
            "start": cuts[i],
            "end": cuts[i + 1],
            "duration": round(cuts[i + 1] - cuts[i], 3),
            "transition": trans_cycle[i % len(trans_cycle)],
        })
    return scenes


def build_sync_payload(
    duration_s: float,
    aspect: str = "16:9",
    transcript_path: str | Path | None = None,
    audio_path: str | Path | None = None,
    num_scenes: int = 3,
) -> dict[str, Any]:
    """Build complete runtime subtitle & timing config injected into HTML compositions."""
    audio_dur = get_audio_duration(Path(audio_path)) if audio_path else None
    transcript = load_transcript(transcript_path) if transcript_path else None

    if audio_path and not audio_dur:
        raise ValueError("Audio file missing or unreadable")
    if transcript and not transcript["words"]:
        raise ValueError("Transcript has no usable words")
    if transcript and transcript["words"]:
        last_start = -1
        for w in transcript["words"]:
            if not (last_start <= w["start"] and 0 <= w["start"] < w["end"] and math.isfinite(w["end"])):
                raise ValueError(f"Invalid or unordered word timestamps: {w}")
            last_start = w["start"]
        last_word_end = max(w["end"] for w in transcript["words"])
        effective_dur = max(audio_dur or 0.0, last_word_end + 0.6, 4.0)
    elif audio_dur:
        effective_dur = max(audio_dur, 4.0)
    else:
        effective_dur = float(duration_s)

    max_words = 4 if aspect == "9:16" else 6
    words = transcript["words"] if transcript else []
    captions = group_captions(words, max_words=max_words) if words else []
    scenes = compute_scene_timings(effective_dur, num_scenes=num_scenes, transcript=transcript)

    return {
        "duration": round(effective_dur, 3),
        "aspect": aspect,
        "language": transcript["language"] if transcript else None,
        "audio_duration": audio_dur,
        "scenes": scenes,
        "words": words,
        "captions": captions,
    }


def export_srt(captions: list[dict[str, Any]], out_srt: Path) -> Path:
    def _fmt(t: float) -> str:
        ms = int(round(t * 1000))
        h, ms = divmod(ms, 3_600_000)
        m, ms = divmod(ms, 60_000)
        s, ms = divmod(ms, 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

    lines = []
    for idx, grp in enumerate(captions, 1):
        txt = " ".join(w["word"] for w in grp["words"])
        lines.extend([str(idx), f"{_fmt(grp['start'])} --> {_fmt(grp['end'])}", txt, ""])
    out_srt.parent.mkdir(parents=True, exist_ok=True)
    out_srt.write_text("\n".join(lines), encoding="utf-8")
    return out_srt
