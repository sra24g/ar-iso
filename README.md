# AR-ISP v3.0.1 — Visual-First 2D Motion Graphics Studio Platform

HyperFrames + Remotion motion craft + FFmpeg + Google Colab GPU (Whisper) 2D motion graphics and short-form explainer production platform — with **Zero Neon / Zero Glow**, **9 muted editorial palettes**, **6 verified YouTube Shorts editing archetypes**, a reusable GSAP/SVG animation library, voice-synced subtitles, and an automated pre-export Quality Gate.

*(Old 3D product ad architecture archived under `backups/pre_2d_migration_20261222/`.)*

## Core Production Modes

1. **`saas-ui`** — Cream, terracotta, slate floating UI cards, animated charts & CLI terminal.
2. **`dark-tech`** — Deep muted navy (`#1d2d44`), steel blue (`#6e9bb5`), mustard (`#d4a23c`) accents, animated SVG circuit & system-flow diagrams *(zero neon/glow)*.
3. **`vector-documentary`** — Flat-shaded SVG narrator character, archival parchment card, mustard highlight sweep.
4. **`bangla-explainer`** — Cream/beige, bold **`Hind Siliguri` + `Noto Sans Bengali`** (`HarfBuzz` native shaping via Chromium!), terracotta/mustard highlights, SVG educator character, voice-synced captions.

## v3.0.1 Reference-Backed Short-Form Archetypes

See [.agents/skills/ar-isp/references/reference_style_library.md](./.agents/skills/ar-isp/references/reference_style_library.md):
- `dark_editorial_listicle` (segmented progress HUD, count-up hook, typewriter prompt, `CREATE → MARKETPLACE` dual card click-flip)
- `cream_neobrutalist` (dot-grid cream, hard offset ink shadows, tilted starburst, angled footer dock, Bangla digits)
- `split_diagram_explainer` (50/50 split stage + middle-seam highlight pill, re-skinned zero-neon)
- `soft_glass_explainer` (soft pastel glass, blur-to-sharp kinetic Bangla typography, timeline & hub-spoke network)
- `deep_navy_browser` (persistent `1/N` badge, interactive browser simulation, Excel/waveform/tabs, honesty micro-footer)
- `keynote_ice_white` (`60fps` optional preset, blurred icon-grid hook, red-X paid-tool replacement slash stamps)

## Quick Commands

```powershell
# Health check
python scripts/system_health.py

# Mandatory Prompt Expansion (detects language, format, archetype, palette, caption style & CTA)
python core/prompt_expander.py "টাকা জমানো নিয়ে reel" --out projects/my_reel/plan.json

# Render any mode (preview + QC frames + QA report)
python core/motion_pipeline.py --mode bangla-explainer --project-id my_bn_video --format 9:16 --fps 30

# Run v3.0.1 verification suite
pytest tests/test_ar_isp.py
```

## Key Locations

- Unified Master Skill: `.agents/skills/ar-isp/SKILL.md`
- Reference Style Library (6 Shorts): `.agents/skills/ar-isp/references/reference_style_library.md`
- Motion Rules: `.agents/skills/ar-isp/references/motion_design_rules.md`
- Reusable Animation Library: `assets/vendor/arisp_anim_lib.js`
- Shared Deterministic Runtime: `assets/vendor/arisp_runtime.js`
- Zero-Neon Muted Palettes (9): `assets/vendor/arisp_palettes.json`
- HyperFrames Runner & Micro-SFX Synth: `engines/hyperframes/render_html_video.py`
- Export Presets (incl. `vertical_1080x1920_60fps`): `.agents/skills/ar-isp/presets/export_presets.json`
- Quality Gate: `core/quality_gate.py`
