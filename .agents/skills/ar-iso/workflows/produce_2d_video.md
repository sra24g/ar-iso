# Workflow: Produce a 2D Motion Graphics Video

Run from the AR-ISO project root:

1. Check PC health:
   ```powershell
   python scripts/system_health.py
   ```
2. Optional reference check:
   ```powershell
   python core/reference_analyzer.py <url_or_path> --out projects/<id>/reference_spec.json
   ```
3. For every YouTube video, complete [mandatory YouTube pre-production](../SKILL.md#mandatory-youtube-pre-production) before TTS, animation or rendering. Verify the script and SEO package first. For other videos, write new narration with [Script Writing Pro](../script_writing_pro.md) before TTS. Preserve supplied scripts unless asked to rewrite them. Follow the master skill narration priority. Use ElevenLabs, then Gemini API, then offline eSpeak NG. For supplied recordings or to refine estimated word timings, optionally use faster-whisper on Colab GPU.
   Run `colab/ar_iso_motion_graphics.ipynb` and save `<name>.words.json` locally.
4. Select mode (`saas-ui`, `dark-tech`, `vector-documentary`, `bangla-explainer`) and format (`16:9` -> `1920x1080`, `9:16` -> `1080x1920`, default `30fps`).
5. Prepare an original composition for the brief. Review the editing guide before final delivery. Use a separate preview ID and --preview. Add --template projects/<id>/index.html for a trusted custom composition. Without it these commands render template demos.
   ```powershell
   python core/motion_pipeline.py --mode bangla-explainer --project-id draft_bn --format 9:16-540p --preview --fps 12 --resume

   # Standard 16:9 (1920x1080 @ 30fps)
   python core/motion_pipeline.py --mode bangla-explainer --project-id my_bn_16x9 --format 16:9

   # Vertical 9:16 Shorts/Reels (1080x1920 @ 30fps) with auto-synced captions & audio timing
   python core/motion_pipeline.py --mode bangla-explainer --project-id my_bn_9x16 --format 9:16 --transcript path/to/vo.words.json --audio path/to/vo.mp3
   ```
6. Visually inspect extracted frames under `renders/qc_frames/<project_id>/` for cut-off text, overlap, transition glitches, and Bengali conjunct shaping.
7. Confirm quality_gate.json passed and review the actual video. Deliver verified MP4 from `exports/` with `projects/<project_id>/quality_report.md`.
