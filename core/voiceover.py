"""Narration providers in fixed priority order. Keep keys out of logs and reports."""
from __future__ import annotations
import argparse
import base64
import http.client
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from dotenv import dotenv_values
from subtitle_sync import get_audio_duration

ROOT = Path(__file__).resolve().parents[1]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def post(url, header, key, payload):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(),
                                 headers={header: key, "Content-Type": "application/json"})
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as response:
        return json.load(response)


def elevenlabs(text, lang, dest, cfg):
    voice = cfg.get("ELEVENLABS_VOICE_ID") or "21m00Tcm4TlvDq8ikWAM"
    model = cfg.get("ELEVENLABS_MODEL") or "eleven_v3"
    result = post("https://api.elevenlabs.io/v1/text-to-speech/" +
                  urllib.parse.quote(voice, safe="") + "/with-timestamps?output_format=mp3_44100_128",
                  "xi-api-key", cfg["ELEVENLABS_API_KEY"],
                  {"text": text, "model_id": model, "language_code": lang})
    dest.write_bytes(base64.b64decode(result["audio_base64"], validate=True))
    return voice, result.get("alignment")


def gemini(text, lang, dest, cfg):
    voice = cfg.get("GEMINI_TTS_VOICE") or "Kore"
    model = cfg.get("GEMINI_TTS_MODEL") or "gemini-3.8-flash-tts"
    style = "Natural expressive Bengali narration" if lang == "bn" else "Clear natural English narration"
    result = post("https://generativelanguage.googleapis.com/v1beta/interactions",
                  "x-goog-api-key", cfg["GEMINI_API_KEY"],
                  {"model": model, "input": [{"type":"user_input", "content":[
                      {"type":"text", "text":text, "annotations":[{"type":"speech_metadata", "style":style}]}]}],
                   "response_format":{"type":"audio"},
                   "generation_config":{"speech_config":[{"voice":voice}]}})
    blocks = [part for step in result["steps"] if step.get("type") == "model_output"
              for part in step["content"] if part.get("type") == "audio"]
    if len(blocks) != 1:
        raise ValueError("Expected a single narration track")
    dest.write_bytes(base64.b64decode(blocks[0]["data"], validate=True))
    return voice, None


def local(text, lang, dest, cfg):
    subprocess.run([sys.executable, str(ROOT / "core/local_speech.py"), lang, str(dest)],
                   input=text.encode(), capture_output=True, check=True, timeout=120)
    return "espeak-ng-" + lang, None


def timings(text, duration, alignment):
    if alignment:
        try:
            chars = "".join(alignment["characters"])
            start = alignment["character_start_times_seconds"]
            end = alignment["character_end_times_seconds"]
            words = [{"word": m.group(), "start": round(float(start[m.start()]), 3),
                      "end": round(float(end[m.end()-1]), 3)} for m in re.finditer(r"\S+", chars)]
            if (chars.split() == text.split() and all(0 <= w["start"] < w["end"] <= duration + .1 for w in words)
                    and all(a["end"] <= b["start"] for a,b in zip(words,words[1:]))):
                return words, "provider"
        except (ValueError, TypeError, IndexError, KeyError):
            pass
    tokens = text.split()
    weights = [max(2,len(t)) + (3 if t.endswith(("।",".","!","?")) else 1) for t in tokens]
    scale = duration / sum(weights)
    words, pos = [], 0
    for token, weight in zip(tokens, weights):
        words.append(dict(word=token, start=round(pos*scale,3), end=round((pos+weight)*scale,3)))
        pos += weight
    return words, "estimated"


def encode(source, output):
    subprocess.run(["ffmpeg","-nostdin","-v","error","-xerror","-y","-i",str(source),
                    "-map","0:a:0","-vn","-ar","44100","-ac","1","-b:a","160k",str(output)],
                   check=True, capture_output=True, timeout=120)
    duration = get_audio_duration(output)
    if not duration or duration < 0.1:
        raise ValueError("Empty speech")
    levels = subprocess.run(["ffmpeg","-nostdin","-i",str(output),"-af","volumedetect","-f","null","-"],
                            capture_output=True, check=True, timeout=120)
    peak = re.search(rb"max_volume:\s*(-?[\d.]+)",levels.stderr)
    if not peak or float(peak[1]) < -50:
        raise ValueError("Silent speech")
    return duration


def synthesize(text, out_dir, lang=None):
    text = text.strip()
    if not text or "\x00" in text:
        raise ValueError("Supply a non-empty narration script")
    lang = lang or ("bn" if re.search(r"[\u0980-\u09ff]", text) else "en")
    if lang not in {"bn","en"}:
        raise ValueError("Choose bn or en")
    folder = Path(out_dir)
    folder.mkdir(parents=True, exist_ok=True)
    cfg = {**dotenv_values(ROOT / ".env", interpolate=False), **os.environ}
    attempts = []
    with tempfile.TemporaryDirectory(dir=folder) as temp:
        for name, key, provider in [("ElevenLabs","ELEVENLABS_API_KEY",elevenlabs),
                                    ("Gemini","GEMINI_API_KEY",gemini),("Local",None,local)]:
            if key and not (cfg.get(key) or "").strip():
                attempts.append({"provider":name,"status":"missing_key"})
                continue
            source = Path(temp) / (name + ".audio")
            output = Path(temp) / "vo.mp3"
            try:
                voice, alignment = provider(text, lang, source, cfg)
                duration = encode(source, output)
                words, timing = timings(text, duration, alignment)
            except (OSError, ValueError, KeyError, TypeError, http.client.HTTPException, subprocess.SubprocessError,
                    RuntimeError, IndexError, EOFError) as exc:
                reason = f"HTTP {exc.code}" if isinstance(exc,urllib.error.HTTPError) else type(exc).__name__
                attempts.append({"provider":name,"status":reason})
                continue
            attempts.append({"provider":name,"status":"ok"})
            payload = dict(engine=name, voice=voice, language=lang, script=text, words=words,
                           timing=timing, attempts=attempts, duration=duration,
                           segments=[dict(start=words[0]["start"],end=words[-1]["end"],text=text)])
            info = Path(temp) / "vo.words.json"
            info.write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding="utf8")
            output.replace(folder/"vo.mp3")
            info.replace(folder/"vo.words.json")
            return payload
    raise RuntimeError("All narration providers failed: " + json.dumps(attempts))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("script",type=Path)
    parser.add_argument("--out",required=True,type=Path)
    parser.add_argument("--language",choices=["bn","en"])
    args = parser.parse_args()
    report = synthesize(args.script.read_text(encoding="utf-8-sig"),args.out,args.language)
    print(json.dumps({k:report[k] for k in ("engine","timing","duration","attempts")},indent=2))
