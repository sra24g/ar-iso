---
name: ar-isp
description: >-
  Autonomous Rendering & Intelligent Studio Platform (AR-ISP v3.0.1) Master Skill
  for visual-first 2D animated videos and high-retention Shorts/Reels (explainers,
  UI listicles, SaaS ads, documentaries, Bangla educational content) using mandatory
  prompt expansion, 9 muted editorial palettes (zero neon/glow), 6 reference-verified
  short-form editing archetypes, a reusable GSAP/SVG animation library, 4 voice-synced
  subtitle modes, micro-SFX audio ducking, and an automated pre-export Quality Gate.
---

# AR-ISP v3.0.1 — Visual-First 2D Animation & Short-Form Studio

Single unified Master Skill at `.agents/skills/ar-isp/SKILL.md`. Zero hardcoded paths.

## 1. Mandatory Prompt Expansion (Step 0)
For any short or vague request (e.g., `"rain video"`, `"টাকা জমানো নিয়ে reel"`, `"app er ad"`), run [workflows/prompt_expansion.md](./workflows/prompt_expansion.md) via `core/prompt_expander.py` **before coding**:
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
- **APPROVED PALETTES (`assets/vendor/arisp_palettes.json`, 9 total):**
  - Core: `editorial_rain`, `warm_savings`, `slate_app`, `muted_tech`, `archival_doc`
  - Added in v3.0.1 (from 6 analyzed Shorts): `dark_editorial_listicle`, `cream_neobrutalist`, `soft_glass_explainer`, `keynote_ice_white`
- When adapting dark tech/code split-screen references that originally use glowing neon borders, **preserve layout & motion grammar while strictly re-skinning to `muted_tech` or `dark_editorial_listicle`**.

## 4. Reusable Animation Library (`assets/vendor/arisp_anim_lib.js`)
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

## 5. Runtime, Transitions & Caption Modes (`assets/vendor/arisp_runtime.js`)
- **Camera:** `100% → 108%` subtle push-in on every scene.
- **Transitions (`0.4–0.6s`):** `slide`, `wipe`, `zoom`, plus v3.0.1 **`blur_fade`** and **`focus_pop`**.
- **Split-screen helper:** `setupSplitStage()` for 50/50 talking-head + top diagram layouts.
- **4 Subtitle Modes (`captionStyle`):**
  - `dock_pill`: dark rounded pill with terracotta border + amber active-word highlight pill in footer dock
  - `seam_pill`: compact single-line pill centered on the 50/50 split divider
  - `clean_inline`: crisp bare white text with single steel-blue active word
  - `kinetic_replace`: hides bottom strip when word-by-word blur kinetic headlines carry the VO

## 6. Formats, Audio & Accuracy
- **`16:9`:** `1920×1080 @ 30fps`. **`9:16`:** `1080×1920 @ 30fps` (top `200px` and bottom `350px` clear of key content) — or **`vertical_1080x1920_60fps`** for silky keynote kinetic blur & cursor glides.
- **Audio:** **`-14 LUFS`** (`LRA 2.4–4.8 LU` tight VO dynamics), `AAC 48 kHz`, music ducks smoothly under voice (`sidechaincompress`). Micro-SFX kinds: `slide`/`whoosh_soft`, `blur_fade`, `wipe`, `zoom`/`focus_pop`, `pop`, `tick`, `slash`, `chime`.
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
