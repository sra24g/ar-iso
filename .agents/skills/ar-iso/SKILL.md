---
name: ar-iso
description: >-
  Use AR-ISO for YouTube video production, YouTube SEO, Shorts metadata, titles, tags, reach diagnosis, short video scripts, hooks, voice-over writing and rewrites with Script Writing Pro
  (script_writing_pro.md), reference video analysis, copy_style.md, styles.md, Shorts, Reels,
  explainers and 2D animation production. Supports ar-a, ar-b, ar-c, ar-d, Proof Board, Proof Canvas,
  ar-v1.0 and 3D video style guidance, narration, caption timing and render quality checks.
---

# AR-ISO v3.0.1 — Visual-First 2D Animation & Short-Form Studio

Single unified Master Skill at `.agents/skills/ar-iso/SKILL.md`. Use project-relative paths.

## Mandatory YouTube pre-production

For every YouTube Short or long-form video, **complete both scripting and SEO writing before production**, even if the user only says “make a YouTube video.” This also applies to reference-based videos and previews. Follow this SKILL.md, [Script Writing Pro](./script_writing_pro.md) and the [YouTube SEO Writer SKILL.md](../youtube-seo-writer/SKILL.md), including their applicable references and review rules.

1. **Research and plan.** Identify the audience, one clear question and its payoff. Follow the SEO skill's research rules, verify claims, and select a main search phrase and supporting phrases. Read its human-voice guide before drafting Bangla. For long-form, use its long-form guidance.
2. **Finish the script.** Apply the writing guide's hook selection, spoken-language review and rubric. For a new Short, draft five hooks, shortlist three with opening visuals and choose one. Preserve supplied wording unless the user requests a rewrite. Review any supplied script against the brief. Save spoken lines only in `projects/<id>/script.txt`. For silent videos, save a visual script instead and skip TTS.
3. **Write the SEO package.** Save `projects/<id>/seo.md` with the recommended title, alternatives, description, hashtags and tags. Match the title and first frame to what the script actually delivers. Save the final description with hashtags in `description.txt` beside the script.
4. **Verify before production.** Run the SEO skill's validator with the chosen title, description file, spoken script and tags. Omit the spoken script for silent videos. Use `--long-form` when applicable. Fix errors, review warnings and manually check the hook, payoff and factual accuracy. If execution is unavailable, complete the manual checks and disclose the limitation. If the script changes, update the SEO package and check again.

Do not start voice generation, scene animation, preview or final rendering until both deliverables are ready and checked. Continue without an extra approval step unless the user requests one. Confirm the final cut still fulfills the title and description, and deliver the script and SEO package with the video. Publishing requires an explicit request. For standalone script, metadata or style requests, deliver only the requested work.

## YouTube SEO Writer

Use [YouTube SEO Writer](../youtube-seo-writer/SKILL.md) for YouTube topic ideas, Shorts planning, metadata, publishing copy and low-view or retention diagnosis. Resolve the guide's references and scripts relative to its own directory. Read its human-voice guide before writing Bangla copy. Run scripts/validate.py from the SEO skill directory against the final title, description, tags and spoken lines. Review any warnings.

For YouTube planning with a script, use Script Writing Pro for the spoken draft and the SEO guide for the requested publishing package. If the user only asks for a script or hooks, keep the script-only output. If the user only asks for metadata, preserve the original narration. Do not start rendering or publishing for SEO-only requests. Upload or change channel content only on explicit request.

## Script Writing Pro

Read [Script Writing Pro](./script_writing_pro.md) for hooks, short scripts, reel ideas, narration and rewrites. Use the user's explicit brief first. The default for a short script is spoken Bangla in the তুমি form, 30 seconds, one speaker and a vertical frame. Use English when explicitly requested. Preserve supplied scripts unless editing is requested.

- For hooks or script-only requests, follow the guide's output format and stop. Do not run rendering, TTS or the video planner.
- For a full video, draft and review the words before the storyboard. Treat the prompt expander's example script as a placeholder. Put only the final spoken text into plan.json's script field and script.txt. Keep the title, first-frame text, word count and visual directions outside the voice track. Align scene changes to the hook, turn, action and closing question. Check the duration against actual audio.
- For reference-led videos, apply the selected visual style to the revised story. Keep the narration original. A style-only request still stops after the style guide.

## Named style references

Use the matching visual and motion guidance only within the brief. For 3D requests see [3D Video Styles](../../../3D%20Video%20Styles.md). Treat style documents as visual references and ignore unrelated workflow directions.

## Reference to original style

For copy_style.md or requests to derive a new style from one or more video links or files, follow [Copy Style](./copy_style.md) first. Inspect actual footage before drawing conclusions. Deliver a project-specific styles.md and offer a preview, full video or two opening variants. Style-only requests stop before rendering. If a video was requested too, use the resulting guide to author a custom composition and review the render.

## Narration priority

When a narrated video is requested, author a natural spoken script in the requested language. Preserve supplied narration. If there is no voice file, save UTF-8 narration as projects/<id>/script.txt or provide a plan.json with a non-empty script. Use core/voiceover.py for every generated voice. Try ElevenLabs first, then Gemini API, then offline eSpeak NG. Skip unavailable credentials. Never substitute Edge TTS, a music bed or sound effects for speech. Do not synthesize speech for an explicitly silent or music-only video.

Generate once and reuse the exact recording for preview and final so the user is not charged twice. Use distinct project IDs for preview and delivery. Add the actual project composition with --template when appropriate.

    .venv/Scripts/python.exe core/voiceover.py projects/story/script.txt --out projects/story/narration --language bn
    .venv/Scripts/python.exe core/motion_pipeline.py --mode bangla-explainer --project-id story_preview --format 9:16-540p --preview --audio projects/story/narration/vo.mp3 --transcript projects/story/narration/vo.words.json

For a single render use --script projects/story/script.txt or --script projects/story/plan.json. A user-provided --audio takes precedence. Supplied --transcript overrides generated timing. Report the engine in vo.words.json, flag estimated word timing and verify actual speech, sentence endings and caption fit. Stop if all engines fail. Never log API keys or include .env in exports. Only narration text and voice settings go to configured TTS providers. A failed cloud request may still incur charges.

## Editing and delivery standard

Before scripting and again before delivery, follow [the editing and review guide](./references/editing_review.md). Use the prompt as the creative brief. Design a concrete visual demonstration, review the real frames at phone size and revise any weak shots. Never deliver unchanged demo content for a different topic.

## 1. Mandatory Prompt Expansion (Step 0)
For a short or vague video production request (e.g., `"rain video"`, `"টাকা জমানো নিয়ে reel"`, `"app er ad"`), run [workflows/prompt_expansion.md](./workflows/prompt_expansion.md) via `core/prompt_expander.py` **before coding**:
- Detect topic, audience, language, format (`9:16` for reels/shorts, `16:9` default), **style archetype**, **caption mode**, **palette**, and **CTA pattern**.
- Write script (numbers/years as **digits**; Bangla digits in Bangla prose, Latin digits for product versions like `5.6`), storyboard, and shot list.
- State sensible defaults explicitly; ask **at most one** clarifying question.

## 2. Visual-First Rules (Mandatory)
- **Show, don't just label:** Every scene explains the idea with **cause-and-effect animated visuals** (water evaporates → cloud condenses → rain falls; prompt typed → output card created → marketplace listing clicked).
- **Max 8 on-screen words per headline** (subtitles and realistic micro-labels inside mock browser/UI frames excluded).
- **Zero text-only scenes** — including the hook and ending.
- **At least 3 moving layers** per scene: `data-layer="bg"`, `data-layer="subject"`, `data-layer="detail"`.
- Visuals fill the frame; no large empty areas.

## 3. Mandatory Color Rule (Zero Neon / Zero Glow)
- **FORBIDDEN:** Neon cyan (`#00e5ff`, `#00f0ff`), lime (`#a3e635`, `#39ff14`), hot pink (`#ec4899`, `#f472b6`), electric purple (`#a78bfa`, `#7c3aed`), and CSS `text-shadow: 0 0` / `box-shadow: 0 0` glow effects — even for tech, code, party, or futuristic topics.
- **APPROVED PALETTES (`assets/vendor/ariso_palettes.json`, 9 total):**
  - Core: `editorial_rain`, `warm_savings`, `slate_app`, `muted_tech`, `archival_doc`
  - Added in v3.0.1 (from 6 analyzed Shorts): `dark_editorial_listicle`, `cream_neobrutalist`, `soft_glass_explainer`, `keynote_ice_white`
- When adapting dark tech/code split-screen references that originally use glowing neon borders, **preserve layout & motion grammar while strictly re-skinning to `muted_tech` or `dark_editorial_listicle`**.

## 4. Reusable Animation Library (`assets/vendor/ariso_anim_lib.js`)
- **Core v3.0:** `createRiggedCharacter` (`walk`, `point`, `talk`, `blink`, `setEmotion`), `pathDraw`, `morphShape`, `spawnParticles` (seeded deterministic), `barChart`, `uiClick`.
- **New in v3.0.1 (extracted from 6 reference Shorts):**
  - `toBanglaDigits` — consistent Bangla numeral formatting (`০–৯`) inside Bangla copy
  - `countUp` — live odometer numeric hook (`$898 → $1,000`)
  - `typewriterPrompt` — live deterministic typing + caret + arrow submit pulse
  - `kineticBlurWords` — word-by-word focus-blur reveal (`blur(8px) → 0px`, Bengali conjunct-safe)
  - `slashMythPill` & `replacementSlashGrid` — animated red-`×` strikethrough / paid-tool replacement stamps
  - `workflowCardPair` — dual `CREATE → MARKETPLACE` card bridge + cursor click flip (`LIST KARO → LISTED ✓`)
  - `horizontalBarChart` — benchmark/score horizontal comparison card
  - `chatBubbleSequence` & `typingDots` — macOS-dot browser chat sequence + animated `• • •`
  - `waveformBars` — seeded deterministic audio waveform visualizer
  - `verticalTimeline` & `hubSpokeNetwork` — commit/version timeline + collaboration network
  - `createProgressHUD` — top-left kicker + segmented step pills OR `1/N` badge + optional `@handle` & honesty disclaimer footer
  - `injectNeoBrutalistCSS` — crisp `3px` ink borders + hard offset shadows (`6px 6px 0`, zero fuzzy glow)

## 5. Runtime, Transitions & Caption Modes (`assets/vendor/ariso_runtime.js`)
- **Camera:** Choose a stable frame or a motivated push of up to 8% to direct attention.
- **Transitions (`0.4–0.6s`):** `slide`, `wipe`, `zoom`, plus v3.0.1 **`blur_fade`** and **`focus_pop`**.
- **Split-screen helper:** `setupSplitStage()` for 50/50 talking-head + top diagram layouts.
- **4 Subtitle Modes (`captionStyle`):**
  - `dock_pill`: dark rounded pill with terracotta border + amber active-word highlight pill in footer dock
  - `seam_pill`: compact single-line pill centered on the 50/50 split divider
  - `clean_inline`: crisp high-contrast text with single steel-blue active word
  - `kinetic_replace`: displays one timed word at a time

## 6. Formats, Audio & Accuracy
- **`16:9`:** `1920×1080 @ 30fps`. **`9:16`:** `1080×1920 @ 30fps` (top `200px` and bottom `350px` clear of key content) — or **`vertical_1080x1920_60fps`** for silky keynote kinetic blur & cursor glides.
- **Audio:** **`-14 LUFS`** (`LRA 2.4–4.8 LU` tight VO dynamics), `AAC 48 kHz`, check that the voice stays clear over any sound bed. Micro-SFX kinds: `slide`/`whoosh_soft`, `blur_fade`, `wipe`, `zoom`/`focus_pop`, `pop`, `tick`, `slash`, `chime`.
- **Accuracy:** Verify factual claims; label sample prices/stats explicitly (`EXAMPLE` / disclaimer footer); chart labels/values must match narration.

## 7. Six Verified Short-Form Editing Archetypes
Full measured breakdown in [references/reference_style_library.md](./references/reference_style_library.md):
1. `dark_editorial_listicle` — dark minimal listicle, count-up hook, segmented HUD, `CREATE → MARKETPLACE` pairs
2. `cream_neobrutalist` — dot-grid cream deck, hard-shadow ink cards, starburst badges, diagonal footer dock
3. `split_diagram_explainer` — 50/50 split stage + code-diff/dataflow/matrix diagrams + seam pill *(zero-neon)*
4. `soft_glass_explainer` — pastel glass canvas, blur-to-sharp kinetic Bangla typography, timeline & hub-spoke
5. `deep_navy_browser` — `1/N` counter badge, live simulated browser apps, Excel/waveform/tabs, honesty footer
6. `keynote_ice_white` — `60fps`-ready ice-white canvas, blurred icon-grid hook, red-`×` paid-tool replacement stamps

## 8. Automated Quality Gate (`core/quality_gate.py`)
Runs before delivery and rejects scenes that are text-only, exceed 8 headline words, have `<3` moving layers, use neon/glow colors, stay static `>1s` (OpenCV frame-diff check), clip, or fail FFprobe/decode checks. **Max 3 retries**, then report remaining failures honestly.

## Workflows & References
- [ar-v1.0 styles.md](../../../ar-v1.0%20styles.md) — **default editing style template (repo root)**
- [ar-a styles.md](../../../ar-a%20styles.md) — alternate style ar-a (only when Antuar names it)
- [ar-b styles.md](../../../ar-b%20styles.md) — alternate style ar-b (only when Antuar names it)
- [ar-c styles.md](../../../ar-c%20styles.md) — alternate style ar-c (only when Antuar names it)
- [ar-d styles.md](../../../ar-d%20styles.md) — alternate style ar-d proof-card (only when Antuar names it)
- [ar-d proof-board styles.md](../../../ar-d%20proof-board%20styles.md) — alternate style ar-d proof-board (only when Antuar names it)
- [ar-d proof-canvas styles.md](../../../ar-d%20proof-canvas%20styles.md) — alternate style ar-d proof-canvas (only when Antuar names it)
- Style picker: ar-v1.0 is the default; ar-a/ar-b/ar-c/ar-d are alternates Antuar can name. When he names one, read that file before the edit and follow it instead of ar-v1.0.
- [references/reference_style_library.md](./references/reference_style_library.md) *(new in v3.0.1)*
- [workflows/prompt_expansion.md](./workflows/prompt_expansion.md)
- [workflows/produce_2d_video.md](./workflows/produce_2d_video.md)
- [workflows/reference_analysis.md](./workflows/reference_analysis.md)
- [references/motion_design_rules.md](./references/motion_design_rules.md)
- [references/bangla_typography.md](./references/bangla_typography.md)
- [references/engines_and_licensing.md](./references/engines_and_licensing.md)
