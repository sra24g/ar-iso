"""AR-ISP v2.0 Unified 2D Motion Graphics Production Pipeline."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path("C:/ar-isp")
sys.path.insert(0, str(ROOT / "engines" / "hyperframes"))
sys.path.insert(0, str(ROOT / "core"))

from job_queue import claim_job, create_job, update_job_status  # noqa: E402
from qa_verifier import verify_video  # noqa: E402
from render_html_video import render_html_video, validate_contract  # noqa: E402

MODE_TEMPLATES = {
    "saas-ui": ROOT / "templates" / "saas-ui" / "index.html",
    "dark-tech": ROOT / "templates" / "dark-tech" / "index.html",
    "vector-documentary": ROOT / "templates" / "vector-documentary" / "index.html",
    "bangla-explainer": ROOT / "templates" / "bangla-explainer" / "index.html",
}


def run_mode(
    mode: str,
    project_id: str,
    width: int = 1280,
    height: int = 720,
    fps: int = 24,
    audio_file: str | None = None,
    crf: int = 20,
) -> dict:
    template = MODE_TEMPLATES[mode]
    contract = validate_contract(template)
    if not contract["valid"]:
        raise RuntimeError(f"Contract invalid for {mode}: {contract}")

    proj_dir = ROOT / "projects" / project_id
    proj_dir.mkdir(parents=True, exist_ok=True)
    qc_dir = ROOT / "renders" / "qc_frames" / project_id
    out_mp4 = ROOT / "exports" / f"{project_id}.mp4"

    jid = f"{project_id}_{mode}"
    create_job(
        job_id=jid,
        project_id=project_id,
        product_id=mode,
        scene_id="main",
        output_directory=str(proj_dir),
        resolution=[width, height],
        fps=fps,
        duration_seconds=int(contract["duration_s"]),
        engine="hyperframes_chrome_cdp_ffmpeg",
        quality_preset="final_1080p" if width >= 1920 else "hd_720p",
    )
    claim_job(jid, worker="local_chrome_cdp")

    try:
        render_info = render_html_video(
            html_path=template,
            output_mp4=out_mp4,
            width=width,
            height=height,
            fps=fps,
            style=mode,
            audio_file=audio_file,
            crf=crf,
            qc_dir=qc_dir,
        )
        qa = verify_video(
            video_path=out_mp4,
            expected_width=width,
            expected_height=height,
            expected_duration_s=contract["duration_s"],
            expected_fps=fps,
            report_dir=proj_dir,
        )
        (proj_dir / "render_meta.json").write_text(
            json.dumps({"contract": contract, "render": render_info, "qa_passed": qa["passed"]}, indent=2),
            encoding="utf-8",
        )
        mirror_dest = ROOT / "cloud" / "drive_mirror" / "final_ads" / out_mp4.name
        mirror_dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(out_mp4, mirror_dest)
        update_job_status(jid, "completed" if qa["passed"] else "failed", error=None if qa["passed"] else str(qa["checks"]), output_file=str(out_mp4))
        return {"mode": mode, "output": str(out_mp4), "qa_passed": qa["passed"], "size_mb": qa.get("size_mb"), "qc_frames": render_info["qc_frames"]}
    except Exception as exc:
        update_job_status(jid, "failed", error=str(exc))
        raise


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=list(MODE_TEMPLATES.keys()), required=True)
    p.add_argument("--project-id", required=True)
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--height", type=int, default=720)
    p.add_argument("--fps", type=int, default=20)
    p.add_argument("--audio", default=None)
    p.add_argument("--crf", type=int, default=20)
    args = p.parse_args()
    print(json.dumps(run_mode(args.mode, args.project_id, args.width, args.height, args.fps, args.audio, args.crf), indent=2))


if __name__ == "__main__":
    main()
