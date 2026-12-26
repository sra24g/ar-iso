# AR-ISO v2.0 Migration & Installation Report

Date: 2026-12-22
Backup of v1.0 3D system: `C:/ar-iso/backups/pre_2d_migration_20261222/` (69 files, 7.94 MB)

## Engine & Tool Verification

| Component | Status | Version / Source | Notes |
| --- | --- | --- | --- |
| HyperFrames | Verified | `0.10.62` (`heygen-com/hyperframes`, Apache-2.0) | `npx --yes hyperframes@0.10.62 --version` OK; local Chrome CDP contract runner in `engines/hyperframes/render_html_video.py` |
| Remotion Antigravity Plugin | Partial (documented) | `remotion-dev/antigravity-plugin` | `agy plugin install` cloned repo then hit Windows directory rename lock (`Access is denied`). All **14 official Remotion skill reference modules** are cached and active under `remotion-video/references/`. Retry `agy plugin install` manually when unlocked. |
| Motion Design Skill | Adapted | `haidrrrry/claude-remotion-skill` (MIT) | Saved to `engines/remotion/motion_design_source.md` & adapted into `.agents/skills/ar-iso/references/motion_design_rules.md` |
| FFmpeg / FFprobe | Ready | `9.0.2-full_build` | Video assembly, `-14 LUFS`, QA verification |
| Bangla Fonts | Installed offline | `HindSiliguri-{Regular,SemiBold,Bold}.ttf` + `NotoSansBengali.ttf` | Rendered via Chromium **HarfBuzz** (verified Pillow has `PIL_raqm: False`) |
| Google Chrome | Reused | `159.0.8154.112` | Powers deterministic HyperFrames CDP rendering (zero duplicate 400 MB browser download) |
| CS Computer Skill | Reused | `2.2.0` (`interactive`, `emergency_stop: false`) | Primary desktop automation tool preserved |
| Colab GPU Notebook | Ready | `colab/ar_iso_motion_graphics.ipynb` | Faster-Whisper Bangla/English word-level timestamps only (does not waste GPU on HTML/CSS rendering) |
| Blender / Local AI | NOT Installed | Excluded by policy | Protects Intel i3-5005U / 12 GB RAM / ~15 GB free disk |

## Removed Obsolete 3D Components (After Backup & Passing v2.0 Acceptance Tests)
- `frontend/studio.js`, `frontend/studio.css`, `frontend/index.html` (Three.js/Spline 3D studio)
- `core/perfume_ad_renderer.py`, `core/product_analyzer.py`, `core/creative_director.py`, `core/studio_pipeline.py`
- `colab/ar_iso_free_gpu.ipynb` (old 3D notebook)
- `projects/perfume_luxury_001/`, `exports/perfume_luxury_001_final_ad.mp4`, `renders/perfume_luxury_001/`
- Old 3D job JSONs (`perfume_luxury_001_*.json`)
- Old 3D skill references (`cloud_first_3d_stack.md`, `styles_and_pacing.md`, `drive_and_colab.md`)
