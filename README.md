# AR-ISP v2.0 — AI-Powered 2D Motion Graphics Studio Platform

Replaced the old 3D product advertisement architecture (backed up to `backups/pre_2d_migration_20261222/`) with a **HyperFrames + Remotion + Motion Design Craft + FFmpeg + Google Colab GPU (Whisper)** 2D motion graphics and explainer video production platform.

## Four Production Modes

1. **`saas-ui`** — Terracotta, cream, charcoal floating UI cards, animated charts & CLI terminal.
2. **`dark-tech`** — Deep navy, neon cyan, gold accents, animated SVG circuit & HUD telemetry.
3. **`vector-documentary`** — Flat-shaded SVG narrator character, archival parchment card, yellow highlight sweep.
4. **`bangla-explainer`** — Cream/beige, bold **`Hind Siliguri` + `Noto Sans Bengali`** (`HarfBuzz` native shaping via Chromium!), red/yellow highlights, SVG educator character, bottom subtitle strip.

## Quick Commands

```powershell
# Health check
python C:\ar-isp\scripts\system_health.py

# Render any mode (preview + QC frames + QA report)
python C:\ar-isp\core\motion_pipeline.py --mode bangla-explainer --project-id my_bn_video --width 1280 --height 720 --fps 24

# Start Command Dashboard (http://127.0.0.1:8787/)
python C:\ar-isp\backend\server.py
```

## Key Locations

- Unified Master Skill: `.agents/skills/ar-isp/SKILL.md`
- HyperFrames Runner: `engines/hyperframes/render_html_video.py`
- Mode Templates: `templates/{saas-ui,dark-tech,vector-documentary,bangla-explainer}/index.html`
- Bengali Fonts (offline): `assets/fonts/HindSiliguri-*.ttf`, `assets/fonts/NotoSansBengali.ttf`
- Colab GPU Whisper Notebook: `colab/ar_isp_motion_graphics.ipynb`
- Reference Analyzer: `core/reference_analyzer.py`
- Verified Exports: `exports/demo_*.mp4`
