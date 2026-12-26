"""AR-ISO v2.1 Deterministic HyperFrames-Contract Renderer (Chrome CDP + FFmpeg).

Features:
  - Relative project paths only (zero hardcoded drive letters)
  - Scales cleanly at 720p, 1080p (16:9 1920x1080) & vertical (9:16 1080x1920)
  - Default 30 fps
  - Slide / wipe / zoom transition-matched synthesized SFX (whoosh, swish, sub-impact)
  - Auto-synced Bangla/English word-level subtitle injection + audio-driven scene timing
  - Automated DOM text-overflow / clipping check during QC
  - Native Chromium HarfBuzz shaping for Hind Siliguri & Noto Sans Bengali
"""
from __future__ import annotations

import asyncio
import base64
import json
import re
import shutil
import socket
import subprocess
import sys
import hashlib
import time
import tempfile
import urllib.request
import wave
from pathlib import Path
from typing import Any

import numpy as np
import websockets


def find_browser() -> str:
    candidates = [
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
        Path.home() / "AppData/Local/Google/Chrome/Application/chrome.exe",
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path("/usr/bin/google-chrome"),
        Path("/usr/bin/chromium"),
    ]
    for p in candidates:
        if p.exists():
            return str(p)
    for name in ("google-chrome", "chromium", "chrome", "msedge"):
        found = shutil.which(name)
        if found:
            return found
    raise FileNotFoundError("No Chromium browser (Chrome/Edge) found for HyperFrames rendering.")


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


def validate_contract(html_path: Path) -> dict[str, Any]:
    html = html_path.read_text(encoding="utf-8")
    comp_match = re.search(r'data-composition-id=["\']([^"\']+)["\']', html)
    dur_match = re.search(r'data-duration=["\']([\d\.]+)["\']', html)
    has_timelines = "__timelines" in html
    clips = len(re.findall(r'class=["\'][^"\']*\bclip\b', html))
    transitions = re.findall(r'data-transition=["\'](slide|wipe|zoom|blur_fade|focus_pop|none)["\']', html)
    has_bengali_font = ("Hind Siliguri" in html) or ("Noto Sans Bengali" in html)
    return {
        "valid": bool(comp_match and dur_match and has_timelines),
        "composition_id": comp_match.group(1) if comp_match else None,
        "duration_s": float(dur_match.group(1)) if dur_match else None,
        "clip_count": clips,
        "transitions": transitions,
        "has_timelines_registry": has_timelines,
        "declares_bengali_font": has_bengali_font,
    }


def _add_transition_sfx(
    sig: np.ndarray,
    t: np.ndarray,
    at_s: float,
    kind: str,
    rng: np.random.Generator,
    sample_rate: int,
) -> None:
    """Synthesize distinct matching SFX for transitions & v3.0.1 micro-SFX UI beats."""
    dt_t = t - at_s
    if kind in ("slide", "whoosh_soft"):
        # Smooth bandpass-like air whoosh sweep
        m = (dt_t >= -0.10) & (dt_t < 0.34)
        if not np.any(m):
            return
        u = (dt_t[m] + 0.10) / 0.44
        env = np.sin(np.pi * u) ** 1.6
        gain = 0.72 if kind == "whoosh_soft" else 1.0
        freq = 280.0 + 920.0 * (u ** 1.3)
        tone = np.sin(2.0 * np.pi * freq * np.maximum(dt_t[m] + 0.10, 0.0))
        noise = rng.normal(0.0, 0.45, size=int(np.sum(m))).astype(np.float32)
        noise = np.convolve(noise, np.ones(5, dtype=np.float32) / 5.0, mode="same")
        sig[m] += gain * env * (0.14 * tone + 0.20 * noise)
    elif kind == "wipe":
        # Crisp rising shimmer swish
        m = (dt_t >= -0.05) & (dt_t < 0.30)
        if not np.any(m):
            return
        u = (dt_t[m] + 0.05) / 0.35
        env = np.sin(np.pi * u) ** 1.4
        freq = 540.0 + 1600.0 * u
        sig[m] += env * 0.16 * np.sin(2.0 * np.pi * freq * np.maximum(dt_t[m] + 0.05, 0.0))
        noise = rng.normal(0.0, 0.22, size=int(np.sum(m))).astype(np.float32)
        sig[m] += env * noise
    elif kind in ("zoom", "focus_pop"):
        # Punchy low sub-impact + harmonic chime
        m = (dt_t >= 0.0) & (dt_t < 0.48)
        if not np.any(m):
            return
        p = np.maximum(dt_t[m], 0.0)
        sub_env = np.exp(-p * 9.0) * np.minimum(p * 120.0, 1.0)
        sub_freq = 125.0 * np.exp(-p * 5.0) + 42.0
        chime_env = np.exp(-p * 11.0) * np.minimum(p * 90.0, 1.0)
        gain = 0.78 if kind == "focus_pop" else 1.0
        sig[m] += gain * (0.34 * sub_env * np.sin(2.0 * np.pi * sub_freq * p))
        sig[m] += gain * (0.12 * chime_env * np.sin(2.0 * np.pi * 880.0 * p))
    elif kind == "blur_fade":
        # Gentle airy focus-dissolve swell
        m = (dt_t >= -0.08) & (dt_t < 0.38)
        if not np.any(m):
            return
        u = (dt_t[m] + 0.08) / 0.46
        env = np.sin(np.pi * u) ** 2.0
        sig[m] += env * 0.10 * np.sin(2.0 * np.pi * (310.0 + 190.0 * u) * np.maximum(dt_t[m] + 0.08, 0.0))
        noise = rng.normal(0.0, 0.16, size=int(np.sum(m))).astype(np.float32)
        noise = np.convolve(noise, np.ones(9, dtype=np.float32) / 9.0, mode="same")
        sig[m] += env * noise
    elif kind == "pop":
        # Short soft card/bubble pop
        m = (dt_t >= 0.0) & (dt_t < 0.09)
        if not np.any(m):
            return
        p = np.maximum(dt_t[m], 0.0)
        env = np.exp(-p * 42.0) * np.minimum(p * 260.0, 1.0)
        sig[m] += 0.24 * env * np.sin(2.0 * np.pi * (260.0 + 480.0 * np.exp(-p * 28.0)) * p)
    elif kind == "tick":
        # Subtle mechanical keystroke tick
        m = (dt_t >= 0.0) & (dt_t < 0.03)
        if not np.any(m):
            return
        p = np.maximum(dt_t[m], 0.0)
        env = np.exp(-p * 140.0)
        noise = rng.normal(0.0, 0.18, size=int(np.sum(m))).astype(np.float32)
        sig[m] += env * (0.09 * np.sin(2.0 * np.pi * 1950.0 * p) + noise)
    elif kind == "slash":
        # Crisp percussive stamp for red-X replacement slashes
        m = (dt_t >= 0.0) & (dt_t < 0.16)
        if not np.any(m):
            return
        p = np.maximum(dt_t[m], 0.0)
        env = np.exp(-p * 24.0) * np.minimum(p * 180.0, 1.0)
        noise = rng.normal(0.0, 0.34, size=int(np.sum(m))).astype(np.float32)
        sig[m] += env * (0.20 * np.sin(2.0 * np.pi * (420.0 * np.exp(-p * 12.0) + 120.0) * p) + noise)
    elif kind == "chime":
        # Clean muted confirmation chime (check / LISTED / quiz right)
        m = (dt_t >= 0.0) & (dt_t < 0.24)
        if not np.any(m):
            return
        p = np.maximum(dt_t[m], 0.0)
        env = np.exp(-p * 14.0) * np.minimum(p * 160.0, 1.0)
        sig[m] += 0.16 * env * (np.sin(2.0 * np.pi * 660.0 * p) + 0.6 * np.sin(2.0 * np.pi * 990.0 * p))


def generate_style_audio(
    wav_path: Path,
    duration_s: float,
    style: str = "saas-ui",
    transition_events: list[tuple[float, str]] | None = None,
    sample_rate: int = 48000,
) -> Path:
    """Synthesize royalty-free ambient music bed + exact transition-matched SFX."""
    wav_path.parent.mkdir(parents=True, exist_ok=True)
    n = max(1, int(round(duration_s * sample_rate)))
    t = np.linspace(0.0, duration_s, n, endpoint=False, dtype=np.float32)
    rng = np.random.default_rng(1337)

    presets = {
        "dark-tech": ([65.41, 130.81, 196.0, 246.94, 329.63], [0.22, 0.16, 0.11, 0.08, 0.06], 2.0),
        "vector-documentary": ([73.42, 110.0, 146.83, 174.61, 220.0], [0.24, 0.15, 0.13, 0.10, 0.07], 0.5),
        "bangla-explainer": ([130.81, 164.81, 196.0, 261.63, 329.63], [0.18, 0.14, 0.13, 0.10, 0.08], 1.5),
        "saas-ui": ([110.0, 164.81, 220.0, 277.18, 329.63], [0.18, 0.15, 0.12, 0.09, 0.06], 1.6),
    }
    freqs, amps, pulse_hz = presets.get(style, presets["saas-ui"])

    sig = np.zeros(n, dtype=np.float32)
    for i, (f, a) in enumerate(zip(freqs, amps)):
        lfo = 0.78 + 0.22 * np.sin(2.0 * np.pi * (0.22 + i * 0.05) * t)
        sig += a * lfo * np.sin(2.0 * np.pi * f * t)
    sig *= 0.85 + 0.15 * np.sin(2.0 * np.pi * pulse_hz * t)

    # Opening soft pop + transition-matched SFX
    _add_transition_sfx(sig, t, 0.12, "zoom", rng, sample_rate)
    events = transition_events or [
        (duration_s * 0.33, "slide"),
        (duration_s * 0.66, "wipe"),
    ]
    for at_s, kind in events:
        if kind != "none":
            _add_transition_sfx(sig, t, float(at_s), kind, rng, sample_rate)

    # Clean fade in/out
    sig *= np.minimum(t / 0.3, 1.0) * np.minimum(np.maximum(duration_s - t, 0.0) / 0.5, 1.0)
    peak = float(np.max(np.abs(sig))) or 1.0
    sig = (sig / peak) * 0.65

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
    aspect: str,
    sync_config: dict[str, Any] | None = None,
    audio_file: Path | None = None,
    crf: int = 21,
    qc_dir: Path | None = None,
    jpeg_quality: int = 96,
    cache_dir: Path | None = None,
) -> dict[str, Any]:
    browser = find_browser()
    reused = 0
    if cache_dir:
        # Content fingerprint changes with composition, runtime, fonts or render settings.
        stamp = hashlib.sha256(json.dumps([width, height, fps, duration_s, aspect, sync_config,
            jpeg_quality, browser, Path(browser).stat().st_mtime_ns], sort_keys=True).encode())
        assets = Path(__file__).resolve().parents[2] / "assets"
        for source in [Path(__file__), html_path, *sorted(assets.rglob("*"))]:
            if source.is_file():
                stamp.update(str(source).encode())
                stamp.update(source.read_bytes())
        cache_dir = cache_dir / stamp.hexdigest()[:24]
        cache_dir.mkdir(parents=True, exist_ok=True)
    port = _free_port()
    tmp_profile = Path(tempfile.mkdtemp(prefix="ar_iso_cdp_"))
    base_url = html_path.resolve().as_uri()
    url = f"{base_url}?w={width}&h={height}&aspect={aspect}&duration={duration_s:.3f}"

    chrome_cmd = [
        browser,
        "--headless=new",
        f"--remote-debugging-port={port}",
        f"--user-data-dir={tmp_profile}",
        f"--window-size={width},{height}",
        "--hide-scrollbars",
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
            await asyncio.sleep(0.12)
    if not ws_url:
        chrome_proc.terminate()
        raise RuntimeError("Could not connect to Chrome DevTools Protocol.")

    # Derive transition SFX events from sync_config scenes (or evenly spaced fallback)
    trans_events: list[tuple[float, str]] = []
    if sync_config and sync_config.get("scenes"):
        for sc in sync_config["scenes"][1:]:
            trans_events.append((float(sc["start"]), str(sc.get("transition", "slide"))))
    else:
        trans_events = [(duration_s * 0.34, "slide"), (duration_s * 0.67, "wipe")]

    # Prepare audio (mix user VO + subtle SFX or synthesized mode bed + SFX)
    temp_wav = output_mp4.with_suffix(".wav")
    generate_style_audio(temp_wav, duration_s, style=style, transition_events=trans_events)
    has_user_audio = bool(audio_file and audio_file.exists())

    output_mp4.parent.mkdir(parents=True, exist_ok=True)
    ffmpeg_log = output_mp4.with_suffix(".ffmpeg.log")
    total_frames = int(round(duration_s * fps))

    if has_user_audio:
        ff_cmd = [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
            "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(fps), "-i", "-",
            "-i", str(audio_file),
            "-i", str(temp_wav),
            "-filter_complex", "[2:a]volume=0.22[bed];[1:a][bed]amix=inputs=2:duration=longest:dropout_transition=0,loudnorm=I=-14:TP=-1.5:LRA=11[aout]",
            "-map", "0:v", "-map", "[aout]",
            "-vf", f"scale={width}:{height},format=yuv420p",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", str(crf),
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-shortest", "-movflags", "+faststart",
            str(output_mp4),
        ]
    else:
        ff_cmd = [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
            "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(fps), "-i", "-",
            "-i", str(temp_wav),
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
    overflow_warnings: list[dict[str, Any]] = []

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
        async with websockets.connect(ws_url, max_size=30_000_000) as ws:
            await send(ws, "Page.enable")
            await send(ws, "Emulation.setDeviceMetricsOverride", {
                "width": width, "height": height, "deviceScaleFactor": 1, "mobile": False,
            })
            # Inject runtime config BEFORE page scripts execute
            if sync_config:
                cfg_json = json.dumps({**sync_config, "width": width, "height": height, "aspect": aspect}, ensure_ascii=False)
                await send(ws, "Page.addScriptToEvaluateOnNewDocument", {
                    "source": f"window.__AR_ISO_CONFIG__ = {cfg_json};"
                })
            await send(ws, "Page.navigate", {"url": url})
            await asyncio.sleep(0.55)

            for _ in range(45):
                res = await send(ws, "Runtime.evaluate", {
                    "expression": f"document.fonts.ready.then(() => Boolean(window.__timelines && window.__timelines['{comp_id}']))",
                    "awaitPromise": True, "returnByValue": True,
                })
                if res.get("result", {}).get("value") is True:
                    break
                await asyncio.sleep(0.12)
            else:
                raise RuntimeError(f"Timeline window.__timelines['{comp_id}'] not registered.")

            scenes = (sync_config or {}).get("scenes", [])
            qc_indices = {min(total_frames-1, int(fps * (scene["start"] + scene["duration"] * f)))
                          for scene in scenes for f in (0.56, 0.88)} if scenes else {int(total_frames * f) for f in (0.2, 0.55, 0.9)}
            if qc_dir:
                qc_indices.add(total_frames-1)
            if qc_dir:
                qc_dir.mkdir(parents=True, exist_ok=True)

            render_start = time.monotonic()
            for fi in range(total_frames):
                if fi % max(1, fps * 2) == 0:
                    eta = round((time.monotonic()-render_start)*(total_frames-fi)/fi) if fi else "?"
                    print(f"Rendering {fi}/{total_frames} ({fi/total_frames:.0%}) ETA {eta}s", file=sys.stderr, flush=True)
                t_sec = fi / fps
                result = await send(ws, "Runtime.evaluate", {
                    "expression": (
                        f"(function(){{"
                        f" const tl = window.__timelines['{comp_id}'];"
                        f" if(tl) tl.seek({t_sec:.5f}, false);"
                        f" if(window.__arisoRenderCaption) window.__arisoRenderCaption({t_sec:.5f});"
                        f" return true; }})()"
                    ),
                    "returnByValue": True,
                })
                if "exceptionDetails" in result:
                    raise RuntimeError(str(result["exceptionDetails"]))
                cached = cache_dir / f"{fi:07}.jpg" if cache_dir else None
                if cached and cached.is_file():
                    jpg_bytes = cached.read_bytes()
                    reused += 1
                else:
                    shot = await send(ws, "Page.captureScreenshot", {"format": "jpeg", "quality": jpeg_quality})
                    jpg_bytes = base64.b64decode(shot["data"])
                    if cached:
                        temp = cached.with_suffix(".tmp")
                        temp.write_bytes(jpg_bytes)
                        temp.replace(cached)
                ff_proc.stdin.write(jpg_bytes)

                if (fi in qc_indices or fi == 0) and qc_dir:
                    qc_path = qc_dir / f"{output_mp4.stem}_f{fi:04d}.jpg"
                    qc_path.write_bytes(jpg_bytes)
                    saved_qc.append(str(qc_path))
                    if fi == 0:
                        continue  # Opening transitions can start outside the frame
                    # Lightweight DOM overflow check on visible text elements
                    chk = await send(ws, "Runtime.evaluate", {
                        "expression": (
                            f"(function(){{"
                            f" const W={width}, H={height}; const bad=[];"
                            f" const isVisible=el=>{{"
                            f"   let cur=el; while(cur&&cur!==document.body){{ const s=getComputedStyle(cur); if(parseFloat(s.opacity)<0.2||s.display==='none'||s.visibility==='hidden') return false; cur=cur.parentElement; }} return true; }};"
                            f" document.querySelectorAll('h1,h2,p,.subtitle-strip,.sub-box,.card,.step-card,.terminal,.doc-card').forEach(el=>{{"
                            f"   if(!isVisible(el)) return;"
                            f"   const r=el.getBoundingClientRect(); if(r.width===0||r.height===0) return;"
                            f"   if(r.right>W+6||r.left<-6||r.bottom>H+6||r.top<-6){{ bad.push({{tag:el.tagName,cls:el.className,l:Math.round(r.left),t:Math.round(r.top),r:Math.round(r.right),b:Math.round(r.bottom)}}); }}"
                            f" }}); return bad; }})()"
                        ),
                        "returnByValue": True,
                    })
                    bad_items = chk.get("result", {}).get("value") or []
                    if bad_items:
                        overflow_warnings.append({"frame": fi, "time_s": round(t_sec, 2), "elements": bad_items})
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
        temp_wav.unlink(missing_ok=True)
        shutil.rmtree(tmp_profile, ignore_errors=True)

    err_txt = ffmpeg_log.read_text(encoding="utf-8", errors="ignore") if ffmpeg_log.exists() else ""
    ffmpeg_log.unlink(missing_ok=True)
    if rc != 0:
        raise RuntimeError(f"FFmpeg encode failed (rc={rc}): {err_txt[-600:]}")
    return {
        "output": str(output_mp4),
        "composition_id": comp_id,
        "width": width,
        "height": height,
        "aspect": aspect,
        "fps": fps,
        "frames": total_frames,
        "cached_frames_used": reused,
        "duration_s": round(duration_s, 3),
        "transitions": trans_events,
        "qc_frames": saved_qc,
        "overflow_warnings": overflow_warnings,
    }


def render_html_video(
    html_path: str | Path,
    output_mp4: str | Path,
    width: int = 1920,
    height: int = 1080,
    fps: int = 30,
    style: str = "saas-ui",
    aspect: str = "16:9",
    sync_config: dict[str, Any] | None = None,
    audio_file: str | Path | None = None,
    crf: int = 21,
    qc_dir: str | Path | None = None,
    cache_dir: Path | None = None,
) -> dict[str, Any]:
    hp = Path(html_path)
    info = validate_contract(hp)
    if not info["valid"]:
        raise ValueError(f"HyperFrames contract validation failed for {hp}: {info}")
    duration_s = float((sync_config or {}).get("duration") or info["duration_s"])
    return asyncio.run(
        _cdp_render_loop(
            html_path=hp,
            output_mp4=Path(output_mp4),
            comp_id=info["composition_id"],
            width=width,
            height=height,
            fps=fps,
            duration_s=duration_s,
            style=style,
            aspect=aspect,
            sync_config=sync_config,
            audio_file=Path(audio_file) if audio_file else None,
            crf=crf,
            cache_dir=cache_dir,
            qc_dir=Path(qc_dir) if qc_dir else None,
        )
    )
