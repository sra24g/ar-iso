# Workflow: Produce a 2D Motion Graphics Video

1. Check PC health: `python C:/ar-isp/scripts/system_health.py`
2. Optional reference check: `python C:/ar-isp/core/reference_analyzer.py <url_or_path>`
3. Optional Bangla/English voiceover timestamps: run `colab/ar_isp_motion_graphics.ipynb` on Google Colab GPU.
4. Select mode (`saas-ui`, `dark-tech`, `vector-documentary`, `bangla-explainer`) and customize `templates/<mode>/index.html`.
5. Validate & render preview + QC frames + final MP4:
   ```powershell
   python C:/ar-isp/core/motion_pipeline.py --mode bangla-explainer --project-id my_bn_video --width 1280 --height 720 --fps 24
   ```
6. Visually inspect extracted frames under `C:/ar-isp/renders/qc_frames/` for text clipping, overlaps, and Bengali conjunct accuracy.
7. Deliver verified MP4 from `C:/ar-isp/exports/` with `quality_report.md`.
