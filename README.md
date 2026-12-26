# AR-ISO v3.0.1 — Visual-First 2D Motion Graphics Studio Platform

HyperFrames + Remotion motion craft + FFmpeg + Google Colab GPU (Whisper) 2D motion graphics and short-form explainer production platform — with **Zero Neon / Zero Glow**, **9 muted editorial palettes**, **6 verified YouTube Shorts editing archetypes**, a reusable GSAP/SVG animation library, voice-synced subtitles, and an automated pre-export Quality Gate.

*(Old 3D product ad architecture archived under `backups/pre_2d_migration_20261222/`.)*

## Core Production Modes

1. **`saas-ui`** — Cream, terracotta, slate floating UI cards, animated charts & CLI terminal.
2. **`dark-tech`** — Deep muted navy (`#1d2d44`), steel blue (`#6e9bb5`), mustard (`#d4a23c`) accents, animated SVG circuit & system-flow diagrams *(zero neon/glow)*.
3. **`vector-documentary`** — Flat-shaded SVG narrator character, archival parchment card, mustard highlight sweep.
4. **`bangla-explainer`** — Cream/beige, bold **`Hind Siliguri` + `Noto Sans Bengali`** (`HarfBuzz` native shaping via Chromium!), terracotta/mustard highlights, SVG educator character, voice-synced captions.

## v3.0.1 Reference-Backed Short-Form Archetypes

See [.agents/skills/ar-iso/references/reference_style_library.md](./.agents/skills/ar-iso/references/reference_style_library.md):
- `dark_editorial_listicle` (segmented progress HUD, count-up hook, typewriter prompt, `CREATE → MARKETPLACE` dual card click-flip)
- `cream_neobrutalist` (dot-grid cream, hard offset ink shadows, tilted starburst, angled footer dock, Bangla digits)
- `split_diagram_explainer` (50/50 split stage + middle-seam highlight pill, re-skinned zero-neon)
- `soft_glass_explainer` (soft pastel glass, blur-to-sharp kinetic Bangla typography, timeline & hub-spoke network)
- `deep_navy_browser` (persistent `1/N` badge, interactive browser simulation, Excel/waveform/tabs, honesty micro-footer)
- `keynote_ice_white` (`60fps` optional preset, blurred icon-grid hook, red-X paid-tool replacement slash stamps)

## Voice generation

Use the Studio Script field to choose a UTF-8 .txt or plan.json. A supplied voice file overrides the script. A blank script with no recording leaves only the usual sound design. TTS support covers Bangla and English. Automatic detection uses Bengali script. Pass --language bn or --language en to override detection.

Copy voice-settings.example to .env beside studio.py if absent. Fill in ELEVENLABS_API_KEY, your ELEVENLABS_VOICE_ID if needed, and GEMINI_API_KEY. Environment variables override .env. Keep this local file private. No keys are required for offline speech. Use only scripts you want sent to the configured cloud providers. Each new generation can use credits.

The app calls [ElevenLabs with timestamps](https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps), then [Gemini speech generation](https://ai.google.dev/gemini-api/docs/speech-generation), then local eSpeak NG. If your account uses a different supported model, edit the model setting. The Gemini adapter expects the Interactions API audio response. Local speech is synthetic and less natural. Estimated captions need review.

## Narration priority

When a narrated video is requested, author a natural spoken script in the requested language. Preserve supplied narration. If there is no voice file, save UTF-8 narration as projects/<id>/script.txt or provide a plan.json with a non-empty script. Use core/voiceover.py for every generated voice. Try ElevenLabs first, then Gemini API, then offline eSpeak NG. Skip unavailable credentials. Never substitute Edge TTS, a music bed or sound effects for speech. Do not synthesize speech for an explicitly silent or music-only video.

Generate once and reuse the exact recording for preview and final so the user is not charged twice. Use distinct project IDs for preview and delivery. Add the actual project composition with --template when appropriate.

    .venv/Scripts/python.exe core/voiceover.py projects/story/script.txt --out projects/story/narration --language bn
    .venv/Scripts/python.exe core/motion_pipeline.py --mode bangla-explainer --project-id story_preview --format 9:16-540p --preview --audio projects/story/narration/vo.mp3 --transcript projects/story/narration/vo.words.json

For a single render use --script projects/story/script.txt or --script projects/story/plan.json. A user-provided --audio takes precedence. Supplied --transcript overrides generated timing. Report the engine in vo.words.json, flag estimated word timing and verify actual speech, sentence endings and caption fit. Stop if all engines fail. Never log API keys or include .env in exports. Only narration text and voice settings go to configured TTS providers. A failed cloud request may still incur charges.

## Copy Style

Give [copy_style.md](copy_style.md) and your reference video links or uploads to a video-capable AI. It will inspect accessible footage, write a new projects/<id>/styles.md, and offer a preview, full video or two alternative openings. URL metadata alone cannot establish the editing style. This workflow runs through the AI, outside the Windows render panel. The panel takes trusted HTML compositions for video output.

## YouTube SEO Writer

The [YouTube SEO Writer skill](.agents/skills/youtube-seo-writer/SKILL.md) covers video ideas, hooks, metadata and performance diagnosis. Keep both skill folders together under .agents/skills when installing the pack. The metadata checker can run offline from the project root.

    .venv/Scripts/python.exe -X utf8 .agents/skills/youtube-seo-writer/scripts/validate.py --title "বৃষ্টি কীভাবে হয়?" --tags "বৃষ্টি,জলচক্র"

## Script Writing Pro

[Script Writing Pro](script_writing_pro.md) is integrated into the [AR-ISO skill](.agents/skills/ar-iso/SKILL.md). Ask the AI to draft a reel, rewrite narration or produce five hooks. Short scripts default to conversational Bangla and 30 seconds unless the brief says otherwise. The AI checks the opening, concrete imagery, turn, voice and payoff before handing the script to production.

The Studio Script field takes a finished UTF-8 text file or plan.json. Keep the writing guide and any visual instructions out of this field. The command-line planner creates a brief and example text, while the AI handles creative writing and review.

## Windows studio

Double-click Start Studio.cmd in this directory. A fresh setup needs uv, Chrome, Node.js, Git and FFmpeg with ffprobe on PATH. The launcher sets up the Python 3.12 environment using requirements.txt. On this PC the environment is ready.

Select a template, aspect ratio and resolution. Use Preview for a draft, then Export after reviewing composition and timing. The resolution selector applies to both actions. The Play video button opens the approved MP4. The panel renders the stock template unless you supply your own trusted local HTML composition. Voice and word timestamps are separate optional inputs. Voice alone does not generate subtitles. To retain a previous export, change the project ID.

For quick reviews choose 360p or 540p and 12 fps. For delivery choose 1080p and 30 fps. If interrupted with frame reuse enabled, open the app again with the same ID, settings and cache option. The renderer still replays the timeline, encodes and checks the video. Cached JPEGs occupy disk space in renders/cache. Custom HTML is excluded from reuse.

## Quick Commands

Activate the local environment first or use .venv/Scripts/python.exe in place of python.

    .venv/Scripts/python.exe core/motion_pipeline.py --mode bangla-explainer --project-id draft01 --format 9:16-540p --fps 12 --preview --resume
    .venv/Scripts/python.exe core/motion_pipeline.py --mode bangla-explainer --project-id final01 --format 9:16 --fps 30 --duration 12
    .venv/Scripts/python.exe core/quality_gate.py templates/bangla-explainer/index.html --mp4 exports/final01.mp4 --width 1080 --height 1920 --fps 30 --duration 12
    .venv/Scripts/python.exe -m pytest -q

Approved previews go to previews, final videos to exports and a local mirror. Rejected candidates remain in projects/<id>. Read quality_gate.json there for the full decision. The standalone checker skips unspecified preset comparisons and has no live DOM measurements. Check the opening, cuts, caption timing and final frame manually as described in [.agents/skills/ar-iso/references/editing_review.md](.agents/skills/ar-iso/references/editing_review.md). The prompt expander creates a planning document. Adapt the composition before rendering a custom brief.


```powershell
# Health check
python scripts/system_health.py

# Mandatory Prompt Expansion (detects language, format, archetype, palette, caption style & CTA)
python core/prompt_expander.py "টাকা জমানো নিয়ে reel" --out projects/my_reel/plan.json

# Render any mode (preview + QC frames + QA report)
python core/motion_pipeline.py --mode bangla-explainer --project-id my_bn_video --format 9:16 --fps 30

# Run v3.0.1 verification suite
python -m pytest -q
```

## Key Locations

- Unified Master Skill: `.agents/skills/ar-iso/SKILL.md`
- Reference Style Library (6 Shorts): `.agents/skills/ar-iso/references/reference_style_library.md`
- Motion Rules: `.agents/skills/ar-iso/references/motion_design_rules.md`
- Reusable Animation Library: `assets/vendor/ariso_anim_lib.js`
- Shared Deterministic Runtime: `assets/vendor/ariso_runtime.js`
- Zero-Neon Muted Palettes (9): `assets/vendor/ariso_palettes.json`
- HyperFrames Runner & Micro-SFX Synth: `engines/hyperframes/render_html_video.py`
- Export Presets (incl. `vertical_1080x1920_60fps`): `.agents/skills/ar-iso/presets/export_presets.json`
- Quality Gate: `core/quality_gate.py`
