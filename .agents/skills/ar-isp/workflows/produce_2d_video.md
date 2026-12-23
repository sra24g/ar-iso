# Workflow: Produce a 2D Motion Graphics Video

Run from the AR-ISP project root:

1. Check PC health:
   ```powershell
   python scripts/system_health.py
   ```
2. Optional reference check:
   ```powershell
   python core/reference_analyzer.py <url_or_path> --out projects/<id>/reference_spec.json
   ```
3. Optional Bangla/English voiceover word timestamps (`faster-whisper` on Colab GPU):
   Run `colab/ar_isp_motion_graphics.ipynb` and save `<name>.words.json` locally.
4. Select mode (`saas-ui`, `dark-tech`, `vector-documentary`, `bangla-explainer`) and format (`16:9` -> `1920x1080`, `9:16` -> `1080x1920`, default `30fps`).
5. Validate & render preview + QC frames + final MP4:
   ```powershell
   # Standard 16:9 (1920x1080 @ 30fps)
   python core/motion_pipeline.py --mode bangla-explainer --project-id my_bn_16x9 --format 16:9

   # Vertical 9:16 Shorts/Reels (1080x1920 @ 30fps) with auto-synced captions & audio timing
   python core/motion_pipeline.py --mode bangla-explainer --project-id my_bn_9x16 --format 9:16 --transcript path/to/vo.words.json --audio path/to/vo.mp3
   ```
6. Visually inspect extracted frames under `renders/qc_frames/<project_id>/` for cut-off text, overlap, transition glitches, and Bengali conjunct shaping.
7. Deliver verified MP4 from `exports/` with `projects/<project_id>/quality_report.md`.
