"""AR-ISP v3.0 Proof Runner: Synthesize VOs, render 3 vague-prompt videos, run Quality Gate."""
from __future__ import annotations

import asyncio
import base64
import json
import shutil
import socket
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path
from typing import Any

import edge_tts
import websockets

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "engines" / "hyperframes"))
sys.path.insert(0, str(ROOT / "core"))
sys.path.insert(0, str(ROOT / "projects" / "showcase"))

from generate_vo import align_words_to_script  # noqa: E402
from quality_gate import run_quality_gate  # noqa: E402
from render_html_video import find_browser, generate_style_audio, validate_contract  # noqa: E402
from subtitle_sync import get_audio_duration, group_captions, load_transcript  # noqa: E402


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


async def synth_vo(proj_dir: Path) -> dict[str, Any]:
    plan = json.loads((proj_dir / "plan.json").read_text(encoding="utf-8"))
    text = plan["script"]
    voice = plan["detected"]["voice"]
    mp3 = proj_dir / "vo.mp3"
    raw = []
    for att in range(3):
        try:
            raw = []
            c = edge_tts.Communicate(text, voice=voice, rate="+5%", boundary="WordBoundary")
            with mp3.open("wb") as f:
                async for ch in c.stream():
                    if ch["type"] == "audio":
                        f.write(ch["data"])
                    elif ch["type"] == "WordBoundary":
                        st = round(ch["offset"] / 1e7, 3)
                        du = max(0.08, round(ch["duration"] / 1e7, 3))
                        raw.append({"word": ch["text"], "start": st, "end": round(st + du, 3)})
            if raw and mp3.stat().st_size > 2000:
                break
        except Exception:
            if att == 2:
                raise
            await asyncio.sleep(1.5)
    aligned, fixes = align_words_to_script(raw, text)
    payload = {
        "voice": voice, "language": plan["detected"]["language"],
        "script": text, "corrections": fixes, "words": aligned,
        "segments": [{"start": aligned[0]["start"], "end": aligned[-1]["end"], "text": text}],
    }
    (proj_dir / "vo.words.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"VO_OK {proj_dir.name} | voice={voice} | words={len(aligned)} | fixes={fixes} | last_s={aligned[-1]['end']:.2f}", flush=True)
    return payload


async def render_proof(name: str, style: str, transitions: list[str], fps: int = 30) -> dict[str, Any]:
    proj_dir = ROOT / "projects" / "proof" / name
    plan = json.loads((proj_dir / "plan.json").read_text(encoding="utf-8"))
    width, height = plan["detected"]["resolution"]
    aspect = plan["detected"]["format"]
    html_path = proj_dir / "index.html"
    vo_mp3 = proj_dir / "vo.mp3"
    out_mp4 = ROOT / "exports" / "proof" / f"{name}.mp4"
    qc_dir = ROOT / "renders" / "proof_qc" / name
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    qc_dir.mkdir(parents=True, exist_ok=True)

    vo_dur = get_audio_duration(vo_mp3) or 14.0
    duration_s = round(max(13.5, vo_dur + 1.0), 2)
    tr = load_transcript(proj_dir / "vo.words.json")
    captions = group_captions(tr["words"], max_words=4 if aspect == "9:16" else 6)
    step = duration_s / len(transitions)
    scenes = [{"index": i, "start": round(i * step, 3), "end": round((i + 1) * step, 3), "duration": round(step, 3), "transition": transitions[i]} for i in range(len(transitions))]
    trans_events = [(s["start"], s["transition"]) for s in scenes[1:]]

    bed_wav = proj_dir / "_bed.wav"
    generate_style_audio(bed_wav, duration_s, style=style, transition_events=trans_events)
    ffmpeg_log = proj_dir / "_ffmpeg.log"

    info = validate_contract(html_path)
    if not info["valid"]:
        raise RuntimeError(f"Contract invalid for {name}: {info}")
    comp_id = info["composition_id"]

    ff_cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
        "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(fps), "-i", "-",
        "-i", str(vo_mp3), "-i", str(bed_wav),
        "-filter_complex", (
            f"[1:a]apad=whole_dur={duration_s:.3f},volume=1.08,asplit=2[vo_sc][vo_mix];"
            f"[2:a]volume=0.40[mus];"
            f"[mus][vo_sc]sidechaincompress=threshold=0.025:ratio=6:attack=20:release=260[ducked];"
            f"[vo_mix][ducked]amix=inputs=2:duration=first:dropout_transition=0,"
            f"loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
        ),
        "-map", "0:v", "-map", "[aout]", "-t", f"{duration_s:.3f}",
        "-vf", f"scale={width}:{height},format=yuv420p",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart", str(out_mp4),
    ]

    browser = find_browser()
    port = _free_port()
    tmp_profile = Path(tempfile.mkdtemp(prefix="ar_isp_pr_"))
    url = f"{html_path.resolve().as_uri()}?w={width}&h={height}&aspect={aspect}&duration={duration_s:.3f}"
    chrome = subprocess.Popen(
        [
            browser, "--headless=new", f"--remote-debugging-port={port}",
            f"--user-data-dir={tmp_profile}", f"--window-size={width},{height}",
            "--hide-scrollbars", "--disable-gpu-sandbox", "--no-first-run",
            "--no-default-browser-check", "--disable-background-networking",
            "--allow-file-access-from-files", "--disable-extensions", "--mute-audio", "about:blank",
        ],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    ws_url = None
    for _ in range(50):
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list", timeout=1) as resp:
                pg = next((x for x in json.loads(resp.read().decode("utf-8")) if x.get("type") == "page"), None)
                if pg and pg.get("webSocketDebuggerUrl"):
                    ws_url = pg["webSocketDebuggerUrl"]
                    break
        except Exception:
            await asyncio.sleep(0.12)
    if not ws_url:
        chrome.terminate()
        raise RuntimeError("CDP connection failed")

    log_fh = ffmpeg_log.open("wb")
    ff = subprocess.Popen(ff_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=log_fh)
    assert ff.stdin is not None
    total_frames = int(round(duration_s * fps))
    sync_cfg = {"width": width, "height": height, "aspect": aspect, "duration": duration_s, "scenes": scenes, "words": tr["words"], "captions": captions}

    msg_id = 0
    async def send(ws, m, p=None):
        nonlocal msg_id
        msg_id += 1
        cid = msg_id
        await ws.send(json.dumps({"id": cid, "method": m, "params": p or {}}))
        while True:
            d = json.loads(await ws.recv())
            if d.get("id") == cid:
                if "error" in d:
                    raise RuntimeError(f"CDP {m}: {d['error']}")
                return d.get("result", {})

    try:
        async with websockets.connect(ws_url, max_size=30_000_000) as ws:
            await send(ws, "Page.enable")
            await send(ws, "Emulation.setDeviceMetricsOverride", {"width": width, "height": height, "deviceScaleFactor": 1, "mobile": False})
            await send(ws, "Page.addScriptToEvaluateOnNewDocument", {"source": f"window.__AR_ISP_CONFIG__ = {json.dumps(sync_cfg, ensure_ascii=False)};"})
            await send(ws, "Page.navigate", {"url": url})
            await asyncio.sleep(0.55)
            for _ in range(45):
                r = await send(ws, "Runtime.evaluate", {"expression": f"document.fonts.ready.then(()=>Boolean(window.__timelines&&window.__timelines['{comp_id}']))", "awaitPromise": True, "returnByValue": True})
                if r.get("result", {}).get("value") is True:
                    break
                await asyncio.sleep(0.12)
            else:
                raise RuntimeError(f"Timeline missing: {comp_id}")
            for fi in range(total_frames):
                t_sec = fi / fps
                await send(ws, "Runtime.evaluate", {"expression": f"(function(){{const tl=window.__timelines['{comp_id}'];if(tl)tl.seek({t_sec:.5f},false);if(window.__arispRenderCaption)window.__arispRenderCaption({t_sec:.5f});return true;}})()", "returnByValue": True})
                shot = await send(ws, "Page.captureScreenshot", {"format": "jpeg", "quality": 86})
                ff.stdin.write(base64.b64decode(shot["data"]))
    finally:
        if ff.stdin and not ff.stdin.closed:
            ff.stdin.close()
        rc = ff.wait()
        log_fh.close()
        chrome.terminate()
        try:
            chrome.wait(timeout=5)
        except Exception:
            chrome.kill()
        bed_wav.unlink(missing_ok=True)
        shutil.rmtree(tmp_profile, ignore_errors=True)
    ffmpeg_log.unlink(missing_ok=True)
    if rc != 0:
        raise RuntimeError(f"FFmpeg encode failed for {name}")

    sheet = qc_dir / "sheet_1fps.jpg"
    tile = "5x4" if aspect == "9:16" else "4x4"
    sw = 250 if aspect == "9:16" else 420
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(out_mp4), "-vf", f"fps=1,scale={sw}:-1,tile={tile}:padding=6:color=0x1d2d44", "-frames:v", "1", str(sheet)], check=False)

    gate = run_quality_gate(html_path, out_mp4, width, height, duration_s, fps, report_dir=proj_dir)
    out = {"id": name, "resolution": f"{width}x{height}", "duration_s": duration_s, "size_mb": gate["size_mb"], "max_volume_db": gate["max_volume_db"], "gate_passed": gate["passed"], "issues": gate["issues"], "sheet": str(sheet.relative_to(ROOT))}
    print(json.dumps(out, indent=2, ensure_ascii=False), flush=True)
    return out


async def main() -> None:
    specs = [
        ("01_rain_video", "bangla-explainer", ["none", "slide", "wipe", "zoom"]),
        ("02_taka_jomano_reel", "bangla-explainer", ["none", "slide", "wipe", "zoom"]),
        ("03_app_er_ad", "saas-ui", ["none", "slide", "wipe", "zoom"]),
    ]
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("vo", "all"):
        for name, _, _ in specs:
            await synth_vo(ROOT / "projects" / "proof" / name)
    if mode in ("render", "all"):
        for name, st, tr in specs:
            print(f"=== PROOF RENDER: {name} ===", flush=True)
            await render_proof(name, st, tr)


if __name__ == "__main__":
    asyncio.run(main())
