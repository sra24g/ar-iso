"""AR-ISO Showcase Renderer: Chrome CDP + Ducking Music + Transition SFX + 1fps Contact Sheet QC."""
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

import websockets

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "engines" / "hyperframes"))
sys.path.insert(0, str(ROOT / "core"))

from qa_verifier import verify_video  # noqa: E402
from render_html_video import find_browser, generate_style_audio, validate_contract  # noqa: E402
from subtitle_sync import get_audio_duration, group_captions, load_transcript  # noqa: E402


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


def _clamp_duration(raw_dur: float, min_s: float = 15.0, max_s: float = 20.0) -> float:
    return round(min(max_s, max(min_s, raw_dur)), 2)


async def render_showcase_video(
    vid_id: str,
    width: int,
    height: int,
    music_style: str,
    transitions: list[str],
    fps: int = 30,
    crf: int = 21,
) -> dict[str, Any]:
    proj_dir = ROOT / "projects" / "showcase" / vid_id
    html_path = proj_dir / "index.html"
    vo_mp3 = proj_dir / "vo.mp3"
    words_json = proj_dir / "vo.words.json"
    out_mp4 = ROOT / "exports" / "showcase" / f"{vid_id}.mp4"
    qc_dir = ROOT / "renders" / "showcase_qc" / vid_id
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    qc_dir.mkdir(parents=True, exist_ok=True)

    aspect = "9:16" if height > width else "16:9"
    vo_dur = get_audio_duration(vo_mp3) or 14.0
    duration_s = _clamp_duration(vo_dur + 1.15, 15.0, 20.0)

    tr = load_transcript(words_json)
    max_words = 4 if aspect == "9:16" else 6
    captions = group_captions(tr["words"], max_words=max_words)

    num_scenes = len(transitions)
    step = duration_s / num_scenes
    scenes = [
        {
            "index": i,
            "start": round(i * step, 3),
            "end": round((i + 1) * step, 3),
            "duration": round(step, 3),
            "transition": transitions[i],
        }
        for i in range(num_scenes)
    ]
    trans_events = [(s["start"], s["transition"]) for s in scenes[1:]]

    # Synthesize royalty-free ambient music bed + transition-matched SFX
    bed_wav = proj_dir / "_bed.wav"
    generate_style_audio(bed_wav, duration_s, style=music_style, transition_events=trans_events)

    # Pad VO gently with silence at end so video matches exact target 15-20s duration
    ffmpeg_log = proj_dir / "_ffmpeg.log"
    ff_cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
        "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(fps), "-i", "-",
        "-i", str(vo_mp3),
        "-i", str(bed_wav),
        "-filter_complex", (
            f"[1:a]apad=whole_dur={duration_s:.3f},volume=1.08,asplit=2[vo_sc][vo_mix];"
            f"[2:a]volume=0.42[mus];"
            f"[mus][vo_sc]sidechaincompress=threshold=0.025:ratio=6:attack=20:release=260[ducked];"
            f"[vo_mix][ducked]amix=inputs=2:duration=first:dropout_transition=0,"
            f"loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
        ),
        "-map", "0:v", "-map", "[aout]",
        "-t", f"{duration_s:.3f}",
        "-vf", f"scale={width}:{height},format=yuv420p",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", str(crf),
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart",
        str(out_mp4),
    ]

    info = validate_contract(html_path)
    if not info["valid"]:
        raise ValueError(f"Contract invalid for {vid_id}: {info}")
    comp_id = info["composition_id"]

    browser = find_browser()
    port = _free_port()
    tmp_profile = Path(tempfile.mkdtemp(prefix="ar_iso_sc_"))
    url = f"{html_path.resolve().as_uri()}?w={width}&h={height}&aspect={aspect}&duration={duration_s:.3f}"

    chrome_proc = subprocess.Popen(
        [
            browser, "--headless=new", f"--remote-debugging-port={port}",
            f"--user-data-dir={tmp_profile}", f"--window-size={width},{height}",
            "--hide-scrollbars", "--disable-gpu-sandbox", "--no-first-run",
            "--no-default-browser-check", "--disable-background-networking",
            "--allow-file-access-from-files", "--disable-extensions", "--mute-audio",
            "about:blank",
        ],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    ws_url = None
    for _ in range(50):
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list", timeout=1) as resp:
                tabs = json.loads(resp.read().decode("utf-8"))
                pg = next((x for x in tabs if x.get("type") == "page"), None)
                if pg and pg.get("webSocketDebuggerUrl"):
                    ws_url = pg["webSocketDebuggerUrl"]
                    break
        except Exception:
            await asyncio.sleep(0.12)
    if not ws_url:
        chrome_proc.terminate()
        raise RuntimeError("CDP connection failed")

    log_fh = ffmpeg_log.open("wb")
    ff_proc = subprocess.Popen(ff_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=log_fh)
    assert ff_proc.stdin is not None
    total_frames = int(round(duration_s * fps))
    sync_cfg = {
        "width": width, "height": height, "aspect": aspect,
        "duration": duration_s, "scenes": scenes,
        "words": tr["words"], "captions": captions,
    }

    msg_id = 0
    async def send(ws, method: str, params: dict | None = None) -> dict:
        nonlocal msg_id
        msg_id += 1
        cid = msg_id
        await ws.send(json.dumps({"id": cid, "method": method, "params": params or {}}))
        while True:
            data = json.loads(await ws.recv())
            if data.get("id") == cid:
                if "error" in data:
                    raise RuntimeError(f"CDP {method} error: {data['error']}")
                return data.get("result", {})

    try:
        async with websockets.connect(ws_url, max_size=30_000_000) as ws:
            await send(ws, "Page.enable")
            await send(ws, "Emulation.setDeviceMetricsOverride", {
                "width": width, "height": height, "deviceScaleFactor": 1, "mobile": False,
            })
            await send(ws, "Page.addScriptToEvaluateOnNewDocument", {
                "source": f"window.__AR_ISO_CONFIG__ = {json.dumps(sync_cfg, ensure_ascii=False)};"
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
                raise RuntimeError(f"Timeline not ready: {comp_id}")

            for fi in range(total_frames):
                t_sec = fi / fps
                await send(ws, "Runtime.evaluate", {
                    "expression": f"(function(){{const tl=window.__timelines['{comp_id}'];if(tl)tl.seek({t_sec:.5f},false);if(window.__arisoRenderCaption)window.__arisoRenderCaption({t_sec:.5f});return true;}})()",
                    "returnByValue": True,
                })
                shot = await send(ws, "Page.captureScreenshot", {"format": "jpeg", "quality": 86})
                ff_proc.stdin.write(base64.b64decode(shot["data"]))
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
        bed_wav.unlink(missing_ok=True)
        shutil.rmtree(tmp_profile, ignore_errors=True)

    err_txt = ffmpeg_log.read_text(encoding="utf-8", errors="ignore") if ffmpeg_log.exists() else ""
    ffmpeg_log.unlink(missing_ok=True)
    if rc != 0:
        raise RuntimeError(f"FFmpeg error ({vid_id}): {err_txt[-600:]}")

    # Extract 1fps contact sheet inspecting EVERY second
    sheet_path = qc_dir / "sheet_1fps.jpg"
    tile = "6x4" if aspect == "9:16" else "4x5"
    sw = 240 if aspect == "9:16" else 420
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(out_mp4), "-vf", f"fps=1,scale={sw}:-1,tile={tile}:padding=6:color=0x111111", "-frames:v", "1", str(sheet_path)],
        check=False,
    )

    qa = verify_video(out_mp4, width, height, duration_s, fps, report_dir=proj_dir)
    return {
        "id": vid_id,
        "resolution": f"{width}x{height}",
        "duration_s": duration_s,
        "vo_duration_s": vo_dur,
        "size_mb": qa.get("size_mb"),
        "max_volume_db": qa.get("max_volume_db"),
        "qa_passed": qa["passed"],
        "checks": qa["checks"],
        "sheet": str(sheet_path.relative_to(ROOT)),
    }


SHOWCASE_SPECS = [
    ("01_rain_16x9", 1920, 1080, "bangla-explainer", ["none", "slide", "wipe", "zoom", "slide"]),
    ("02_money_9x16", 1080, 1920, "bangla-explainer", ["none", "zoom", "slide", "wipe", "zoom"]),
    ("03_saas_app_16x9", 1920, 1080, "saas-ui", ["none", "slide", "zoom", "wipe", "slide"]),
    ("04_ai_learns_16x9", 1920, 1080, "dark-tech", ["none", "zoom", "wipe", "slide", "zoom"]),
    ("05_1952_doc_16x9", 1920, 1080, "vector-documentary", ["none", "wipe", "zoom", "slide", "wipe"]),
    ("06_food_promo_9x16", 1080, 1920, "saas-ui", ["none", "zoom", "slide", "wipe", "zoom"]),
    ("07_data_story_16x9", 1920, 1080, "saas-ui", ["none", "slide", "wipe", "zoom", "slide"]),
    ("08_bangla_course_9x16", 1080, 1920, "bangla-explainer", ["none", "zoom", "slide", "wipe", "zoom"]),
    ("09_password_16x9", 1920, 1080, "dark-tech", ["none", "slide", "zoom", "wipe", "slide"]),
    ("10_event_9x16", 1080, 1920, "dark-tech", ["none", "zoom", "slide", "wipe", "zoom"]),
]


def main() -> None:
    targets = set(sys.argv[1:]) if len(sys.argv) > 1 else {s[0] for s in SHOWCASE_SPECS}
    results = []
    for spec in SHOWCASE_SPECS:
        if spec[0] not in targets:
            continue
        print(f"=== RENDERING {spec[0]} ({spec[1]}x{spec[2]}) ===", flush=True)
        res = asyncio.run(render_showcase_video(*spec))
        print(json.dumps(res, indent=2), flush=True)
        results.append(res)
    summary_path = ROOT / "projects" / "showcase" / "qa_summary_partial.json"
    summary_path.write_text(json.dumps(results, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
