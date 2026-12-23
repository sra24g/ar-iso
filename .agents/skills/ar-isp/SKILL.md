---
name: ar-isp
description: >-
  Autonomous Rendering & Intelligent Studio Platform (AR-ISP v3.0) Master Skill
  for visual-first 2D animated videos (explainers, reels, SaaS ads,
  documentaries, Bangla educational content) using mandatory prompt expansion,
  muted editorial palettes (zero neon/glow), a reusable GSAP/SVG animation
  library, voice-synced word-level subtitles, FFmpeg audio ducking, and an
  automated pre-export Quality Gate.
---

# AR-ISP v3.0 — Visual-First 2D Animation Studio

Single unified Master Skill at `.agents/skills/ar-isp/SKILL.md`. Zero hardcoded paths.

## 1. Mandatory Prompt Expansion (Step 0)
For any short or vague request (e.g., `"rain video"`, `"টাকা জমানো নিয়ে reel"`, `"app er ad"`), run [workflows/prompt_expansion.md](./workflows/prompt_expansion.md) via `core/prompt_expander.py` **before coding**:
- Detect topic, audience, language, and format (`9:16` for reels/shorts, `16:9` default).
- Write script (numbers/years as **digits**), storyboard, and shot list.
- State sensible defaults explicitly; ask **at most one** clarifying question.

## 2. Visual-First Rules (Mandatory)
- **Show, don't just label:** Every scene explains the idea with **cause-and-effect animated visuals** (water evaporates → cloud condenses → rain falls).
- **Max 8 on-screen words per scene** (subtitles excluded).
- **Zero text-only scenes** — including the hook and ending.
- **At least 3 moving layers** per scene: `data-layer="bg"`, `data-layer="subject"`, `data-layer="detail"`.
- Visuals fill the frame; no large empty areas.

## 3. Mandatory Color Rule (Zero Neon / Zero Glow)
- **FORBIDDEN:** Neon cyan (`#00e5ff`, `#00f0ff`), lime (`#a3e635`, `#39ff14`), hot pink (`#ec4899`, `#f472b6`), electric purple (`#a78bfa`, `#7c3aed`), and CSS `text-shadow: 0 0` / `box-shadow: 0 0` glow effects — even for tech, party, or futuristic topics.
- **APPROVED PALETTES (`assets/vendor/arisp_palettes.json`):** Cream `#f5efe2`, navy `#1d2d44`, terracotta `#b85d43`, olive `#5f7145`, mustard `#d4a23c`, charcoal `#232528`, slate blue `#4a647d` / `#6e9bb5`.

## 4. Reusable Animation Library (`assets/vendor/arisp_anim_lib.js`)
- Rigged SVG characters (`createRiggedCharacter`: `walk`, `point`, `talk`, `blink`, `setEmotion`).
- Motion primitives with **anticipation, easing, overshoot (`back.out`), follow-through, and staggering**: `pathDraw`, `morphShape`, `spawnParticles` (seeded deterministic), `barChart` (labeled axes + matching narration values), `uiClick`.
- Runtime (`assets/vendor/arisp_runtime.js`): `100%→108%` camera push-in, `slide`/`wipe`/`zoom` transitions (`0.4–0.6s`) + matching SFX, voice-synced active-word subtitles (max 2 lines, single active word, digits for numbers, correct Bangla conjuncts via Chromium HarfBuzz).

## 5. Formats, Audio & Accuracy
- **`16:9`:** `1920×1080 @ 30fps`. **`9:16`:** `1080×1920 @ 30fps` (top `200px` and bottom `350px` clear of key content).
- **Audio:** `-14 LUFS`, `AAC 48 kHz`, music ducks smoothly under voice (`sidechaincompress`), SFX synced to visual actions.
- **Accuracy:** Verify factual claims and cite sources; label sample data explicitly; chart labels/values must match narration.

## 6. Automated Quality Gate (`core/quality_gate.py`)
Runs before delivery and rejects scenes that are text-only, exceed 8 on-screen words, have `<3` moving layers, use neon/glow colors, stay static `>1s` (OpenCV frame-diff check), clip, or fail FFprobe/decode checks. **Max 3 retries**, then report remaining failures honestly.

## Workflows & References
- [workflows/prompt_expansion.md](./workflows/prompt_expansion.md)
- [workflows/produce_2d_video.md](./workflows/produce_2d_video.md)
- [workflows/reference_analysis.md](./workflows/reference_analysis.md)
- [references/motion_design_rules.md](./references/motion_design_rules.md)
- [references/bangla_typography.md](./references/bangla_typography.md)
- [references/engines_and_licensing.md](./references/engines_and_licensing.md)
