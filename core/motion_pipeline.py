"""AR-ISP v2.1 Unified 2D Motion Graphics Production Pipeline.

- Zero hardcoded paths (relative to project root)
- Supports 16:9 (1920x1080) & 9:16 (1080x1920) with default 30fps
- Auto-syncs Bangla/English faster-whisper word timestamps & audio-driven scene timing
- Transition-matched SFX (slide, wipe, zoom) + DOM overflow QC
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "engines" / "hyperframes"))
sys.path.insert(0, str(ROOT / "core"))

from job_queue import claim_job, create_job, update_job_status  # noqa: E402
from qa_verifier import verify_video  # noqa: E402
from render_html_video import render_html_video, validate_contract  # noqa: E402
from subtitle_sync import build_sync_payload, export_srt  # noqa: E402

MODE_TEMPLATES = {
    "saas-ui": ROOT / "templates" / "saas-ui" / "index.html",
    "dark-tech": ROOT / "templates" / "dark-tech" / "index.html",
    "vector-documentary": ROOT / "templates" / "vector-documentary" / "index.html",
    "bangla-explainer": ROOT / "templates" / "bangla-explainer" / "index.html",
}

FORMAT_MAP = {
    "16:9": (1920, 1080),
    "16:9-720p": (1280, 720),
    "9:16": (1080, 1920),
    "9:16-720p": (720, 1280),
}


def run_mode(
    mode: str,
    project_id: str,
    fmt: str = "16:9",
    width: int | None = None,
    height: int | None = None,
    fps: int = 30,
    duration: float | None = None,
    audio_file: str | None = None,
    transcript_file: str | None = None,
    crf: int = 21,
) -> dict:
    template = MODE_TEMPLATES[mode]
    contract = validate_contract(template)
    if not contract["valid"]:
        raise RuntimeError(f"Contract invalid for {mode}: {contract}")

    fw, fh = FORMAT_MAP[fmt]
    w = width or fw
    h = height or fh
    aspect = "9:16" if h > w else "16:9"

    base_dur = float(duration or contract["duration_s"])
    sync_cfg = build_sync_payload(
        duration_s=base_dur,
        aspect=aspect,
        transcript_path=transcript_file,
        audio_path=audio_file,
        num_scenes=3,
    )
    # Use distinct transitions: slide -> wipe -> zoom (or per-mode flair)
    if len(sync_cfg["scenes"]) >= 3:
        trans_sets = {
            "saas-ui": ["none", "slide", "wipe"],
            "dark-tech": ["none", "zoom", "wipe"],
            "vector-documentary": ["none", "wipe", "zoom"],
            "bangla-explainer": ["none", "slide", "zoom"],
        }
        chosen = trans_sets.get(mode, ["none", "slide", "wipe"])
        for i, sc in enumerate(sync_cfg["scenes"]):
            sc["transition"] = chosen[i % len(chosen)]

    proj_dir = ROOT / "projects" / project_id
    proj_dir.mkdir(parents=True, exist_ok=True)
    qc_dir = ROOT / "renders" / "qc_frames" / project_id
    out_mp4 = ROOT / "exports" / f"{project_id}.mp4"

    if sync_cfg["captions"]:
        export_srt(sync_cfg["captions"], proj_dir / "captions.srt")
    (proj_dir / "sync_config.json").write_text(json.dumps(sync_cfg, indent=2, ensure_ascii=False), encoding="utf-8")

    jid = f"{project_id}_{mode}"
    create_job(
        job_id=jid,
        project_id=project_id,
        product_id=mode,
        scene_id=aspect,
        output_directory=str(proj_dir.relative_to(ROOT)),
        resolution=[w, h],
        fps=fps,
        duration_seconds=int(round(sync_cfg["duration"])),
        engine="hyperframes_chrome_cdp_ffmpeg",
        quality_preset="final_1080p" if max(w, h) >= 1920 else "hd_720p",
    )
    claim_job(jid, worker="local_chrome_cdp")

    try:
        render_info = render_html_video(
            html_path=template,
            output_mp4=out_mp4,
            width=w,
            height=h,
            fps=fps,
            style=mode,
            aspect=aspect,
            sync_config=sync_cfg,
            audio_file=audio_file,
            crf=crf,
            qc_dir=qc_dir,
        )
        qa = verify_video(
            video_path=out_mp4,
            expected_width=w,
            expected_height=h,
            expected_duration_s=sync_cfg["duration"],
            expected_fps=fps,
            report_dir=proj_dir,
        )
        meta = {
            "contract": contract,
            "render": {
                **render_info,
                "output": str(out_mp4.relative_to(ROOT)),
                "qc_frames": [str(Path(p).relative_to(ROOT)) for p in render_info["qc_frames"]],
            },
            "qa_passed": qa["passed"],
            "overflow_warnings": render_info["overflow_warnings"],
        }
        (proj_dir / "render_meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
        mirror_dest = ROOT / "cloud" / "drive_mirror" / "final_ads" / out_mp4.name
        mirror_dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(out_mp4, mirror_dest)
        update_job_status(
            jid,
            "completed" if qa["passed"] else "failed",
            error=None if qa["passed"] else str(qa["checks"]),
            output_file=str(out_mp4.relative_to(ROOT)),
        )
        return {
            "mode": mode,
            "format": fmt,
            "resolution": f"{w}x{h}",
            "fps": fps,
            "duration_s": sync_cfg["duration"],
            "output": str(out_mp4.relative_to(ROOT)),
            "qa_passed": qa["passed"],
            "size_mb": qa.get("size_mb"),
            "overflow_warnings": len(render_info["overflow_warnings"]),
            "qc_frames": meta["render"]["qc_frames"],
        }
    except Exception as exc:
        update_job_status(jid, "failed", error=str(exc))
        raise


def main() -> None:
    p = argparse.ArgumentParser(description="AR-ISP v2.1 Motion Graphics Pipeline")
    p.add_argument("--mode", choices=list(MODE_TEMPLATES.keys()), required=True)
    p.add_argument("--project-id", required=True)
    p.add_argument("--format", dest="fmt", choices=list(FORMAT_MAP.keys()), default="16:9")
    p.add_argument("--width", type=int, default=None)
    p.add_argument("--height", type=int, default=None)
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--duration", type=float, default=None)
    p.add_argument("--audio", default=None)
    p.add_argument("--transcript", default=None, help="faster-whisper *.words.json path")
    p.add_argument("--crf", type=int, default=21)
    args = p.parse_args()
    print(json.dumps(
        run_mode(args.mode, args.project_id, args.fmt, args.width, args.height, args.fps, args.duration, args.audio, args.transcript, args.crf),
        indent=2,
        ensure_ascii=False,
    ))


if __name__ == "__main__":
    main()
