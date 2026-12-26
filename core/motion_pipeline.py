"""AR-ISO v3.0.1 Unified 2D Motion Graphics Production Pipeline.

- Zero hardcoded paths (relative to project root)
- Supports 16:9 (1920x1080) & 9:16 (1080x1920) with default 30fps
- Auto-syncs Bangla/English faster-whisper word timestamps & audio-driven scene timing
- Transition-matched SFX (slide, wipe, zoom) + DOM overflow QC
"""
from __future__ import annotations

import argparse
import json
import shutil
import re
from functools import wraps
from filelock import FileLock
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "engines" / "hyperframes"))
sys.path.insert(0, str(ROOT / "core"))

from voiceover import synthesize
from job_queue import claim_job, create_job, update_job_status  # noqa: E402
from quality_gate import run_quality_gate  # noqa: E402
from render_html_video import render_html_video, validate_contract  # noqa: E402
from subtitle_sync import build_sync_payload, export_srt  # noqa: E402

MODE_TEMPLATES = {
    "saas-ui": ROOT / "templates" / "saas-ui" / "index.html",
    "dark-tech": ROOT / "templates" / "dark-tech" / "index.html",
    "vector-documentary": ROOT / "templates" / "vector-documentary" / "index.html",
    "bangla-explainer": ROOT / "templates" / "bangla-explainer" / "index.html",
}

FORMAT_MAP = {
    "16:9-360p": (640, 360),
    "9:16-360p": (360, 640),
    "16:9-540p": (960, 540),
    "9:16-540p": (540, 960),
    "16:9": (1920, 1080),
    "16:9-720p": (1280, 720),
    "9:16": (1080, 1920),
    "9:16-720p": (720, 1280),
}


def exclusive_project(fn):
    @wraps(fn)
    def locked(mode, project_id, *args, **kwargs):
        if not re.fullmatch(r"[\w-]{1,100}", project_id):
            raise ValueError("Use letters, numbers, underscores or hyphens in project ID")
        folder = ROOT / "render_jobs"
        folder.mkdir(parents=True, exist_ok=True)
        with FileLock(str(folder / f"{project_id}.project.lock"), timeout=0):
            return fn(mode, project_id, *args, **kwargs)
    return locked


@exclusive_project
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
    crf: int = 18,
    caption_style: str = "default",
    preview: bool = False,
    resume: bool = False,
    template_file: str | None = None,
    script: str | None = None,
    language: str | None = None,
) -> dict:
    if resume and template_file:
        raise ValueError("Frame cache is only supported for bundled templates")
    template = Path(template_file).resolve() if template_file else MODE_TEMPLATES[mode]
    contract = validate_contract(template)
    if not contract["valid"]:
        raise RuntimeError(f"Contract invalid for {mode}: {contract}")

    fw, fh = FORMAT_MAP[fmt]
    w = width or fw
    h = height or fh
    if w % 2 or h % 2 or min(w, h, fps) <= 0 or not 0 <= crf <= 51:
        raise ValueError("Expected positive even dimensions, positive fps and CRF 0–51")
    if duration is not None and duration < 1 / fps:
        raise ValueError("Duration must span at least one frame")
    aspect = "9:16" if h > w else "16:9"

    narration = {"engine": "User audio" if audio_file else "No narration"}
    supplied_timing = bool(transcript_file)
    if script and not audio_file:
        path = Path(script)
        content = path.read_text(encoding="utf-8-sig")
        if path.suffix.lower() == ".json":
            plan = json.loads(content)
            content = plan["script"]
            language = language or plan.get("detected", {}).get("language")
        speech_dir = ROOT / "projects" / project_id / "narration"
        speech = synthesize(content, speech_dir, language)
        audio_file = str(speech_dir / "vo.mp3")
        if not transcript_file:
            transcript_file = str(speech_dir / "vo.words.json")
        narration = {k: speech[k] for k in ("engine","voice","attempts","timing")}
    if supplied_timing:
        narration["timing"] = "supplied"
    base_dur = float(duration or contract["duration_s"])
    sync_cfg = build_sync_payload(
        duration_s=base_dur,
        aspect=aspect,
        transcript_path=transcript_file,
        audio_path=audio_file,
        num_scenes=3,
    )
    sync_cfg["captionStyle"] = caption_style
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
    out_mp4 = proj_dir / f"{project_id}.mp4"
    destination = ROOT / ("previews" if preview else "exports") / out_mp4.name

    if not sync_cfg["captions"]:
        (proj_dir / "captions.srt").unlink(missing_ok=True)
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
        duration_seconds=sync_cfg["duration"],
        engine="hyperframes_chrome_cdp_ffmpeg",
        quality_preset="final_1080p" if max(w, h) >= 1920 else "hd_720p",
    )
    if not claim_job(jid, worker="local_chrome_cdp"):
        raise RuntimeError(f"Could not claim {jid}")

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
            cache_dir=ROOT / "renders" / "cache" / project_id if resume else None,
        )
        qa = run_quality_gate(template, out_mp4, w, h, sync_cfg["duration"], fps,
                              proj_dir, render_info["overflow_warnings"])
        if qa["passed"]:
            destination.parent.mkdir(parents=True, exist_ok=True)
            out_mp4.replace(destination)
            report_file = proj_dir / "quality_report.json"
            if report_file.exists():
                report = json.loads(report_file.read_text(encoding="utf8"))
                report["file"] = str(destination)
                report_file.write_text(json.dumps(report, indent=2), encoding="utf8")
                md = report_file.with_suffix(".md")
                if md.exists():
                    md.write_text(md.read_text(encoding="utf8").replace(str(out_mp4), str(destination)), encoding="utf8")
            out_mp4 = destination
            if not preview:
                mirror = ROOT / "cloud" / "drive_mirror" / "final_ads" / destination.name
                mirror.parent.mkdir(parents=True, exist_ok=True)
                partial = mirror.with_suffix(".mp4.part")
                shutil.copy2(destination, partial)
                partial.replace(mirror)
        meta = {
            "contract": contract,
            "render": {
                **render_info,
                "output": str(out_mp4.relative_to(ROOT)),
                "qc_frames": [str(Path(p).relative_to(ROOT)) for p in render_info["qc_frames"]],
            },
            "narration": narration,
            "issues": qa["issues"],
            "qa_passed": qa["passed"],
            "overflow_warnings": render_info["overflow_warnings"],
        }
        (proj_dir / "render_meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
        update_job_status(
            jid,
            "completed" if qa["passed"] else "failed",
            error=None if qa["passed"] else str(qa["issues"]),
            output_file=str(out_mp4.relative_to(ROOT)) if qa["passed"] else None,
        )
        return {
            "mode": mode,
            "format": fmt,
            "resolution": f"{w}x{h}",
            "fps": fps,
            "duration_s": sync_cfg["duration"],
            "output": str(out_mp4.relative_to(ROOT)),
            "narration": narration,
            "issues": qa["issues"],
            "qa_passed": qa["passed"],
            "size_mb": qa.get("size_mb"),
            "overflow_warnings": len(render_info["overflow_warnings"]),
            "qc_frames": meta["render"]["qc_frames"],
        }
    except Exception as exc:
        update_job_status(jid, "failed", error=str(exc))
        raise


def main() -> None:
    p = argparse.ArgumentParser(description="AR-ISO v3.0.1 Motion Graphics Pipeline")
    p.add_argument("--mode", choices=list(MODE_TEMPLATES.keys()), required=True)
    p.add_argument("--project-id", required=True)
    p.add_argument("--format", dest="fmt", choices=list(FORMAT_MAP.keys()), default="16:9")
    p.add_argument("--width", type=int, default=None)
    p.add_argument("--height", type=int, default=None)
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--duration", type=float, default=None)
    p.add_argument("--script", help="UTF-8 narration text file or plan.json. Supplied --audio takes priority.")
    p.add_argument("--language", choices=["bn","en"])
    p.add_argument("--audio", dest="audio_file", default=None)
    p.add_argument("--transcript", dest="transcript_file", default=None, help="faster-whisper *.words.json path")
    p.add_argument("--crf", type=int, default=18)
    p.add_argument("--caption-style", choices=["default","dock_pill","seam_pill","clean_inline","kinetic_replace"], default="default")
    p.add_argument("--resume", action="store_true", help="Save and reuse rendered frames for this project")
    p.add_argument("--preview", action="store_true", help="Keep approved preview out of final delivery")
    p.add_argument("--template", dest="template_file", help="Trusted custom three-scene HTML composition")
    result = run_mode(**vars(p.parse_args()))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    sys.exit(0 if result["qa_passed"] else 1)


if __name__ == "__main__":
    main()
