"""AR-ISP Deterministic HyperFrames-Contract Renderer (Chrome CDP + FFmpeg).

Follows the official HyperFrames HTML/CSS/SVG/GSAP render contract:
  - Root element declares data-composition-id & data-duration (seconds)
  - Timed elements use class="clip", data-start, data-duration
  - Composition registers a paused GSAP timeline at window.__timelines[id]

Reuses the existing local Google Chrome binary via DevTools Protocol (Python websockets)
so we avoid downloading a duplicate 400 MB Chromium binary on tight-disk laptops, AND
gives native Chromium HarfBuzz shaping for Bengali (Hind Siliguri / Noto Sans Bengali)!
"""
from __future__ import annotations

import asyncio
import base64
import json
import math
import os
import re
import socket
import subprocess
import tempfile
import urllib.request
import wave
from pathlib import Path
from typing import Any

import numpy as np
import websockets

CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


def find_browser() -> str:
    for p in CHROME_CANDIDATES:
        if Path(p).exists():
            return p
    raise FileNotFoundError("No Chromium browser (Chrome/Edge) found for HyperFrames rendering.")


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


def validate_contract(html_path: Path) -> dict[str, Any]:
    """Validate core HyperFrames composition contract before rendering."""
    html = html_path.read_text(encoding="utf-8")
    comp_match = re.search(r'data-composition-id=["\']([^"\']+)["\']', html)
    dur_match = re.search(r'data-duration=["\']([\d\.]+)["\']', html)
    has_timelines = "__timelines" in html
    clips = len(re.findall(r'class=["\'][^"\']*\bclip\b', html))
    has_bengali_font = ("Hind Siliguri" in html) or ("Noto Sans Bengali" in html)
    return {
        "valid": bool(comp_match and dur_match and has_timelines),
        "composition_id": comp_match.group(1) if comp_match else None,
        "duration_s": float(dur_match.group(1)) if dur_match else None,
        "clip_count": clips,
        "has_timelines_registry": has_timelines,
        "declares_bengali_font": has_bengali_font,
    }


def generate_style_audio(wav_path: Path, duration_s: float, style: str = "saas-ui", sample_rate: int = 48000) -> Path:
    """Synthesize royalty-free mode-matched ambient bed + crisp transition SFX cues."""
    wav_path.parent.mkdir(parents=True, exist_ok=True)
    n = int(duration_s * sample_rate)
    t = np.linspace(0.0, duration_s, n, endpoint=False, dtype=np.float32)

    if style == "dark-tech":
        freqs = [65.41, 130.81, 196.0, 246.94, 329.63]
        amps = [0.22, 0.16, 0.11, 0.08, 0.06]
        pulse_hz = 2.0
        sfx_freq = 987.77
    elif style == "vector-documentary":
        freqs = [73.42, 110.0, 146.83, 174.61, 220.0]
        amps = [0.24, 0.15, 0.13, 0.10, 0.07]
        pulse_hz = 0.5
        sfx_freq = 587.33
    elif style == "bangla-explainer":
        freqs = [130.81, 164.81, 196.0, 261.63, 329.63]
        amps = [0.18, 0.14, 0.13, 0.10, 0.08]
        pulse_hz = 1.5
        sfx_freq = 783.99
    else:  # saas-ui
        freqs = [110.0, 164.81, 220.0, 277.18, 329.63]
        amps = [0.18, 0.15, 0.12, 0.09, 0.06]
        pulse_hz = 1.6
        sfx_freq = 880.0

    sig = np.zeros(n, dtype=np.float32)
    for i, (f, a) in enumerate(zip(freqs, amps)):
        lfo = 0.78 + 0.22 * np.sin(2.0 * np.pi * (0.2 + i * 0.05) * t)
        sig += a * lfo * np.sin(2.0 * np.pi * f * t)

    # Subtle rhythmic pulse bed
    sig *= 0.84 + 0.16 * np.sin(2.0 * np.pi * pulse_hz * t)

    # Crisp transition pop / whoosh SFX at scene boundaries (guard against negative exp overflow!)
    for frac in (0.04, 0.33, 0.66, 0.88):
        ct = duration_s * frac
        dt_t = t - ct
        pos_dt = np.maximum(dt_t, 0.0)
        m = (dt_t >= 0.0) & (dt_t < 0.35)
        env = np.zeros(n, dtype=np.float32)
        env[m] = np.exp(-pos_dt[m] * 14.0) * np.minimum(pos_dt[m] * 80.0, 1.0)
        sig += env * 0.14 * np.sin(2.0 * np.pi * (sfx_freq * (1.0 + 0.25 * np.exp(-pos_dt * 25.0))) * pos_dt)

    # Fade in / out cleanly
    sig *= np.minimum(t / 0.4, 1.0) * np.minimum((duration_s - t) / 0.6, 1.0)
    peak = float(np.max(np.abs(sig))) or 1.0
    sig = (sig / peak) * 0.62

    delay = int(0.006 * sample_rate)
    right = np.roll(sig, delay)
    right[:delay] = sig[:delay]
    pcm = np.clip(np.stack([sig, right], axis=1) * 32767.0, -32767, 32767).astype(np.int16)

    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(pcm.tobytes())
    return wav_path


async def _cdp_render_loop(
    html_path: Path,
    output_mp4: Path,
    comp_id: str,
    width: int,
    height: int,
    fps: int,
    duration_s: float,
    style: str,
    audio_file: Path | None = None,
    crf: int = 20,
    qc_dir: Path | None = None,
) -> dict[str, Any]:
    browser = find_browser()
    port = _free_port()
    tmp_profile = Path(tempfile.mkdtemp(prefix="ar_isp_cdp_"))
    url = html_path.resolve().as_uri()

    chrome_cmd = [
        browser,
        "--headless=new",
        f"--remote-debugging-port={port}",
        f"--user-data-dir={tmp_profile}",
        f"--window-size={width},{height}",
        "--hide-scrollbars",
        "--disable-gpu-sandbox",
        "--no-first-run",
        "--no-default-browser-check",
        "--disable-background-networking",
        "--allow-file-access-from-files",
        "--disable-extensions",
        "--mute-audio",
        "about:blank",
    ]
    chrome_proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    ws_url = None
    for _ in range(50):
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list", timeout=1) as resp:
                tabs = json.loads(resp.read().decode("utf-8"))
                page = next((x for x in tabs if x.get("type") == "page"), None)
                if page and page.get("webSocketDebuggerUrl"):
                    ws_url = page["webSocketDebuggerUrl"]
                    break
        except Exception:
            await asyncio.sleep(0.15)
    if not ws_url:
        chrome_proc.terminate()
        raise RuntimeError("Could not connect to Chrome DevTools Protocol.")

    # Prepare audio (user voiceover or synthesized mode bed)
    temp_wav = None
    if audio_file and audio_file.exists():
        audio_input = audio_file
    else:
        temp_wav = output_mp4.with_suffix(".wav")
        generate_style_audio(temp_wav, duration_s, style=style)
        audio_input = temp_wav

    output_mp4.parent.mkdir(parents=True, exist_ok=True)
    ffmpeg_log = output_mp4.with_suffix(".ffmpeg.log")
    total_frames = int(round(duration_s * fps))
    ff_cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
        "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(fps), "-i", "-",
        "-i", str(audio_input),
        "-vf", f"scale={width}:{height},format=yuv420p",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", str(crf),
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-shortest", "-movflags", "+faststart",
        str(output_mp4),
    ]
    log_fh = ffmpeg_log.open("wb")
    ff_proc = subprocess.Popen(ff_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=log_fh)
    assert ff_proc.stdin is not None

    msg_id = 0
    saved_qc: list[str] = []

    async def send(ws, method: str, params: dict | None = None) -> dict:
        nonlocal msg_id
        msg_id += 1
        cid = msg_id
        await ws.send(json.dumps({"id": cid, "method": method, "params": params or {}}))
        while True:
            raw = await ws.recv()
            data = json.loads(raw)
            if data.get("id") == cid:
                if "error" in data:
                    raise RuntimeError(f"CDP error in {method}: {data['error']}")
                return data.get("result", {})

    try:
        async with websockets.connect(ws_url, max_size=25_000_000) as ws:
            await send(ws, "Page.enable")
            await send(ws, "Emulation.setDeviceMetricsOverride", {
                "width": width, "height": height, "deviceScaleFactor": 1, "mobile": False,
            })
            await send(ws, "Page.navigate", {"url": url})
            await asyncio.sleep(0.9)
            # Wait for web fonts & timeline registry
            for _ in range(40):
                res = await send(ws, "Runtime.evaluate", {
                    "expression": f"document.fonts.ready.then(() => Boolean(window.__timelines && window.__timelines['{comp_id}']))",
                    "awaitPromise": True, "returnByValue": True,
                })
                if res.get("result", {}).get("value") is True:
                    break
                await asyncio.sleep(0.15)
            else:
                raise RuntimeError(f"Timeline window.__timelines['{comp_id}'] not registered.")

            qc_indices = {int(total_frames * f) for f in (0.12, 0.45, 0.80)} if qc_dir else set()
            if qc_dir:
                qc_dir.mkdir(parents=True, exist_ok=True)

            for fi in range(total_frames):
                t_sec = fi / fps
                await send(ws, "Runtime.evaluate", {
                    "expression": f"(function(){{ const tl = window.__timelines['{comp_id}']; if(tl) tl.seek({t_sec:.5f}, false); return true; }})()",
                    "returnByValue": True,
                })
                shot = await send(ws, "Page.captureScreenshot", {"format": "jpeg", "quality": 92})
                jpg_bytes = base64.b64decode(shot["data"])
                ff_proc.stdin.write(jpg_bytes)
                if fi in qc_indices and qc_dir:
                    qc_path = qc_dir / f"{output_mp4.stem}_f{fi:04d}.jpg"
                    qc_path.write_bytes(jpg_bytes)
                    saved_qc.append(str(qc_path))
    finally:
        if ff_proc.stdin and not ff_proc.stdin.closed:
            ff_proc.stdin.close()
        rc = ff_proc.wait()
        log_fh.close()
        chrome_proc.terminate()
        try:
            chrome_proc.wait(timeout=5)
        except Exception:
            chrome_proc.kill()
        if temp_wav:
            temp_wav.unlink(missing_ok=True)
        # Safe cleanup of temp chrome profile we just created
        import shutil as _sh
        _sh.rmtree(tmp_profile, ignore_errors=True)

    err_txt = ffmpeg_log.read_text(encoding="utf-8", errors="ignore") if ffmpeg_log.exists() else ""
    ffmpeg_log.unlink(missing_ok=True)
    if rc != 0:
        raise RuntimeError(f"FFmpeg encode failed (rc={rc}): {err_txt[-600:]}")
    return {
        "output": str(output_mp4),
        "composition_id": comp_id,
        "width": width,
        "height": height,
        "fps": fps,
        "frames": total_frames,
        "duration_s": duration_s,
        "qc_frames": saved_qc,
    }


def render_html_video(
    html_path: str | Path,
    output_mp4: str | Path,
    width: int = 1280,
    height: int = 720,
    fps: int = 24,
    style: str = "saas-ui",
    audio_file: str | Path | None = None,
    crf: int = 20,
    qc_dir: str | Path | None = None,
) -> dict[str, Any]:
    hp = Path(html_path)
    info = validate_contract(hp)
    if not info["valid"]:
        raise ValueError(f"HyperFrames contract validation failed for {hp}: {info}")
    return asyncio.run(
        _cdp_render_loop(
            html_path=hp,
            output_mp4=Path(output_mp4),
            comp_id=info["composition_id"],
            width=width,
            height=height,
            fps=fps,
            duration_s=float(info["duration_s"]),
            style=style,
            audio_file=Path(audio_file) if audio_file else None,
            crf=crf,
            qc_dir=Path(qc_dir) if qc_dir else None,
        )
    )


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description="AR-ISP HyperFrames-Contract Renderer")
    p.add_argument("html")
    p.add_argument("output")
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--height", type=int, default=720)
    p.add_argument("--fps", type=int, default=24)
    p.add_argument("--style", default="saas-ui")
    p.add_argument("--audio", default=None)
    p.add_argument("--crf", type=int, default=20)
    p.add_argument("--qc-dir", default=None)
    args = p.parse_args()
    res = render_html_video(args.html, args.output, args.width, args.height, args.fps, args.style, args.audio, args.crf, args.qc_dir)
    print(json.dumps(res, indent=2))
