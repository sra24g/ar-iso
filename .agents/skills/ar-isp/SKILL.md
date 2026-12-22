---
name: ar-isp
description: >-
  Autonomous Rendering & Intelligent Studio Platform (AR-ISP) Master Skill for
  AI-powered 2D motion graphics, SaaS UI-card animations, dark-tech explainers,
  2D vector cartoon documentaries, and Bangla educational explainer videos using
  HyperFrames, Remotion, Motion Design craft rules, FFmpeg, Google Colab GPU
  preprocessing, and the existing CS Computer Skill.
---

# AR-ISP — 2D Motion Graphics & Explainer Studio Platform

Single unified Master Skill for `C:/ar-isp/` (**Architecture v2.0 — 2D Motion Graphics Replacement**).

> Old 3D product advertisement architecture (Blender, Spline, Three.js 3D product modeling, perfume/cosmetics rendering) has been backed up to `C:/ar-isp/backups/pre_2d_migration_20261222/` and replaced by this HyperFrames + Remotion + FFmpeg 2D production system.

## Primary Engines

1. **Primary — HyperFrames (`heygen-com/hyperframes`, Apache-2.0, CLI `0.10.62`):**
   - HTML/CSS/SVG/GSAP deterministic video rendering contract (`data-composition-id`, `data-duration`, `class="clip"`, `data-start`, `window.__timelines[id]`).
   - Built-in repo skill ecosystem: `hyperframes`, `hyperframes-registry`, `media-use`, `reverse-any-video` (note: cloud `reverse-any-video` features require HeyGen Pro/auth).
   - Local zero-bloat Chrome CDP runner (`engines/hyperframes/render_html_video.py`) reuses installed Google Chrome (`HarfBuzz` native Bengali shaping) + `FFmpeg 9.0.2`.
2. **Secondary — Remotion (`remotion-dev/antigravity-plugin` & cached `remotion-video` skill):**
   - Use for React/TypeScript reusable component libraries and complex multi-scene compositions.
   - Free for individuals and teams `<= 3` people (commercial OK); teams `4+` require a paid Remotion Company License.
3. **Motion Design Quality Rules (adapted from `haidrrrry/claude-remotion-skill`, MIT):**
   - Zero linear interpolation — always spring/Bezier (`back.out`, `power3.out`, `expo.out`).
   - 2–3 property staggered entrances (`opacity + y + scale`), 3–6 frame offsets.
   - Punchier exits than entrances.
   - 5-layer depth stack (gradient mesh, media/assets, vector/type, grade, vignette).
   - Render → inspect extracted frames → fix visual errors → final export.
4. **Video & Audio Assembly — FFmpeg `9.0.2` / FFprobe:**
   - Frame encoding, `-14 LUFS` loudness normalization, audio mixing, subtitles, frame extraction, black-frame & decode QA.
5. **Cloud Preprocessing — Google Colab Free GPU (`colab/ar_isp_motion_graphics.ipynb`):**
   - Bangla/English `faster-whisper` transcription, word-level timestamps, optional AI illustrations/backdrops.
   - Never waste Colab GPU on ordinary HTML/CSS/SVG rendering.
6. **Desktop Automation — Existing CS Computer Skill (`2.2.0`):**
   - Reuse `C:/Users/antua/.gemini/config/plugins/cs/skills/cs/SKILL.md`. Do NOT create duplicate computer-use tools.

## Four Production Modes

| Mode Key | Style | Template | Key Visuals |
| --- | --- | --- | --- |
| `saas-ui` | SaaS UI-Card Motion Graphics | `templates/saas-ui/index.html` | Terracotta, cream, charcoal, floating UI cards, chart bars, terminal window |
| `dark-tech` | Dark Tech Explainer | `templates/dark-tech/index.html` | Deep navy/obsidian, neon cyan, gold accents, animated SVG circuit & HUD ring |
| `vector-documentary` | 2D Vector Cartoon Documentary | `templates/vector-documentary/index.html` | Flat-shaded SVG narrator rig, archival parchment card, animated yellow highlight |
| `bangla-explainer` | Bangla Educational Explainer | `templates/bangla-explainer/index.html` | Cream/beige, bold `Hind Siliguri` + `Noto Sans Bengali`, red/yellow highlights, SVG educator, bottom subtitle strip |

## Bangla Typography System

- Local bundled fonts in `C:/ar-isp/assets/fonts/`: `HindSiliguri-Regular/SemiBold/Bold.ttf` + `NotoSansBengali.ttf` (with `Nirmala UI` fallback).
- **Mandatory shaping rule:** Never render Bengali conjuncts (`যুক্তবর্ণ`) via Pillow without `libraqm`. Always render via Chromium/HyperFrames (`HarfBuzz` native shaping).

## Automated Pipeline

```text
Reference Video -> core/reference_analyzer.py
Script / VO     -> colab/ar_isp_motion_graphics.ipynb (Faster-Whisper word timestamps)
Scene HTML/SVG  -> templates/<mode>/index.html
Preview & QA    -> core/motion_pipeline.py (contract check + Chrome CDP + FFmpeg + frame QC)
Final Export    -> exports/<project_id>.mp4 + quality_report.md
```

## References & Workflows

- [references/motion_design_rules.md](./references/motion_design_rules.md)
- [references/engines_and_licensing.md](./references/engines_and_licensing.md)
- [references/bangla_typography.md](./references/bangla_typography.md)
- [workflows/produce_2d_video.md](./workflows/produce_2d_video.md)
- [workflows/reference_analysis.md](./workflows/reference_analysis.md)
