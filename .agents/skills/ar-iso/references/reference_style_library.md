# AR-ISO v3.0.1 — Reference Short-Form Style Library

Measured directly from 6 reference YouTube Shorts (full video frames + audio + FFprobe + FFmpeg `ebur128` + OpenCV motion energy + K-means color extraction) on 2026-12-23.

> **Originality & Safety Rule:** Only pacing grammar, layout archetypes, motion physics, typography hierarchy, muted palette mood, and SFX timing are standardized. Never copy copyrighted characters, logos, exact scripts, footage, or music. **Zero-Neon Policy remains strict** — Reference #3's glowing borders are intentionally re-skinned to muted editorial palettes.

## Measured Metrics Summary

| # | Archetype ID | Res / FPS | Dur | Hard Cuts (`>0.28`) | ASL | LUFS | LRA | Motion MAD (mean / p90) | Static % (`<0.35`) | Dominant Palette |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | --- |
| 1 | `dark_editorial_listicle` | `720×1280 @ 29.97` | 84.9s | 1 | 42.5s | -16.5 | 2.4 LU | 4.86 / 12.86 | 29.6% | `#0a0a0a`, `#f4f1ec`, `#ec552c`, `#458c6a`, `#f8d132` |
| 2 | `cream_neobrutalist` | `720×1280 @ 30` | 97.8s | 15 | 6.1s | -15.9 | 3.7 LU | 9.30 / 20.87 | 3.1% | `#fef2df`, `#271911`, `#e5d9c1`, `#e67b2f`, `#2d6d68` |
| 3 | `split_diagram_explainer` | `720×1280 @ 30` | 89.2s | 1 | 44.6s | -14.0 | 2.4 LU | 14.83 / 21.87 | 1.7% | `#030303`, `#d2c4b2`, `#282930`, `#b3a595` *(glows removed in AR-ISO)* |
| 4 | `soft_glass_explainer` | `720×1280 @ 30` | 71.5s | 1 | 35.8s | -12.8 | 3.6 LU | 4.11 / 6.97 | 1.4% | `#f1e9fb`, `#dfd2f7`, `#181723`, `#7f78bb`, `#ea9348` |
| 5 | `deep_navy_browser` | `720×1280 @ 30` | 105.5s | 10 | 9.6s | -21.2 | 3.0 LU | 8.18 / 13.94 | **0.0%** | `#13192b`, `#070a15`, `#f3f5f8`, `#28457b`, `#8c7270` |
| 6 | `keynote_ice_white` | `720×1280 @ 60` | 100.7s | 9 | 10.1s | -12.1 | 4.8 LU | 9.86 / 21.75 | 23.4% | `#f9fafb`, `#e0e7f9`, `#141311`, `#978b76`, `#2a3eb0` |

### Key Cross-Video Insights
- **Continuous canvas beats harsh cuts:** Archetypes #1, #3, #4 stay on one continuous stage and swap cards via slide/morph/blur-dissolve, keeping static frames at `0.0–3.1%` (#2, #3, #4, #5) even with minimal scene cuts.
- **Target loudness:** Sweet spot is **`-14 LUFS`** with tight voice dynamics (**`LRA 2.4–4.8 LU`**).
- **60fps option:** Use `vertical_1080x1920_60fps` for keynote blur-reveal kinetic lists (`keynote_ice_white`) and silky cursor glides.
- **Honesty badges:** Sample prices/mock outputs include small `EXAMPLE` / disclaimer micro-footer text (seen in #1 and #5).

---

## 6 Archetype Blueprints

### 1. `dark_editorial_listicle` (Ref: #1)
- **Palette:** `dark_editorial_listicle` (`#0d0e0c` canvas, `#f5efe2` cream cards, `#d9532f` vermilion, `#d4a23c` ochre, `#2f7d4a` olive).
- **Chrome:** Top-left tiny kicker (`01 — LOGO`), top-right **segmented horizontal progress pills** (active vermilion), bottom-center subtle `@handle`.
- **Hook:** Live **odometer count-up** (`$898 → $1,000`), green value pill, staggered numbered tile strip (`01`..`06`), **red-X strikethrough myth pills** (`X DESIGNING`, `X CODING`).
- **Body Loop (`~10–12s` per item):** Big numeral `NUMBER 01/06` → Cream tool card → **Typewriter prompt box + arrow button** → **`CREATE` → `→` → `MARKETPLACE` dual mini-card** with animated cursor click (`LIST KARO → LISTED ✓`) → bottom yellow tip or red warning pill.
- **CTA:** 3-row numbered rules stack → `COMMENT: KEYWORD|` input + avatar + `FOLLOW` pill.
- **Helpers:** `createProgressHUD`, `countUp`, `typewriterPrompt`, `workflowCardPair`, `slashMythPill`, `waveformBars`.

### 2. `cream_neobrutalist` (Ref: #2)
- **Palette:** `cream_neobrutalist` (`#fdf6e7` dot-grid cream, `#1f1a16` dark ink, `#c95d32` terracotta, `#2f6b70` muted teal, `#d8a33a` mustard).
- **Chrome:** Top-left brand chip + top-right black topic pill + **angled dark-espresso diagonal ribbon footer dock** with crisp terracotta top stripe.
- **Visual Grammar:** `2.5–3px` solid dark borders + **hard offset shadows (`5px 5px 0 #1f1a16`)** (ZERO fuzzy glow!), tilted **starburst sticker badge**, **macOS-dot chat mockup** with animated typing dots (`• • •`), **left-accent-stripe stacked pills**, **horizontal benchmark bar chart**, **ticket-tag pricing cards** (corner hole punch + dual metric comparison), triangle warning card, **static recap thumbnail card** for final ~2s.
- **Typography:** Giant tight Bangla display text with dual-color focal keyword. Consistent **Bangla digits** (`২১`, `৬৪.৮`, `২×`) inside Bangla prose (keep Latin digits for version numbers like `5.6`).
- **Subtitles:** `captionStyle: "dock_pill"` — dark pill with terracotta border and mustard active-word highlight pill inside the diagonal dock.
- **Helpers:** `horizontalBarChart`, `chatBubbleSequence`, `typingDots`, `applyNeoBrutalistCard`, `toBanglaDigits`.

### 3. `split_diagram_explainer` (Ref: #3 — re-skinned Zero-Neon!)
- **Palette:** `muted_tech` (replaces Ref #3's forbidden neon cyan/lime/magenta glowing borders with slate blue `#6e9bb5`, mustard `#d4a23c`, terracotta `#b85d43`, olive `#5f7145`, cream `#f5efe2`!).
- **Layout:** Vertical **50/50 split stage** (`setupSplitStage()`):
  - Top half: dark diagram stage with animated code-diff windows, highlighted contract lines, `x, y → fn() → result` data-flow nodes, proof matrix grid, vertical compiler stack, and CPU byte tiles.
  - Center seam: **`captionStyle: "seam_pill"`** — compact single-line pill with colored active-keyword box right over the divider seam.
  - Bottom half: rounded-corner (`28px`) speaker frame / rigged animated narrator.

### 4. `soft_glass_explainer` (Ref: #4)
- **Palette:** `soft_glass_explainer` (airy `#f3eefb` / `#e8e0f6` soft pastel mesh with gently drifting low-opacity radial orbs, dark ink `#1b1a26`, slate indigo `#4f5d95`, muted rose `#a8647c`, muted amber `#c97e38`).
- **Motion Signature:** **Word-by-word focus-blur kinetic typography** (`blur(8px) → blur(0px)` + slight Y-lift) synced directly to narration, plus **blur-out / blur-in cross-transitions** (`blur_fade`).
- **Subtitles:** `captionStyle: "kinetic_replace"` — no cluttered bottom subtitle strip needed because the giant centered Bangla kinetic phrase *is* the caption!
- **Visuals:** Frosted white elevated cards (`border-radius: 24px`), colored squircle icon tiles, staggered checkmark feature rows, **vertical commit/version timeline** (connector line drawing down through dot nodes + `বর্তমান` pill), and **hub-and-spoke collaboration network** with dotted SVG connectors.
- **Helpers:** `kineticBlurWords`, `verticalTimeline`, `hubSpokeNetwork`, `sceneIn(..., "blur_fade")`.

### 5. `deep_navy_browser` (Ref: #5)
- **Palette:** `muted_tech` / deep navy (`#13192b` → `#0c111e`, slate `#1e2a42`, steel blue `#5a86b5`, cream `#f3f5f8`, amber `#d4a23c`).
- **Chrome:** Top-left **`1/5` counter badge** + uppercase tool name, centered Bangla mini-headline, tiny honesty disclaimer footer (`উদাহরণস্বরূপ, আসল আউটপুট নয়`).
- **Visuals:** Full-height simulated **browser frame chrome** with address bar, live **Google-search-style typing intro**, interactive **spreadsheet formula calculation**, **animated audio waveform bars**, **4-tab switcher (`Mind Map` / `Reports` / `Flashcards` / `Quiz`)**, **Agent build checklist + progress bar**, **bad-vs-good prompt comparison**, and soft amber ethics/safety callout card.
- **Subtitles:** `captionStyle: "clean_inline"` — crisp white text with single steel-blue active word, zero heavy pill box.
- **Helpers:** `createProgressHUD`, `typewriterPrompt`, `waveformBars`, `chatBubbleSequence`.

### 6. `keynote_ice_white` (Ref: #6)
- **Palette:** `keynote_ice_white` (`#f9fafb` white + soft periwinkle wash `#e0e7f9`, dark charcoal ink `#1c212b`, steel royal `#2f539b`, muted terracotta `#b85d43`).
- **Target FPS:** `60fps` optional (`vertical_1080x1920_60fps` preset) for silky kinetic blur & zoom-pan cards.
- **Hook:** **3×3 icon grid starts blurred** behind focus-blur kinetic Bangla headline.
- **Item Loop:** Bengali numeral (`০১`..`০৯`) → elevated app icon tile → **paid-tool replacement tiles stamped with animated red `×` slashes** → rounded showcase frame with smooth zoom/pan + **highlighter sweep pill** + floating tool pill anchored underneath.
- **Ending:** Unblurred 3×3 recap grid → animated `Comment: Guide` box + cursor click `Post` → confirmation pill.
- **Helpers:** `kineticBlurWords`, `replacementSlashGrid`, `typewriterPrompt`, `toBanglaDigits`.

---

## Micro-SFX Sync Taxonomy (All 6 Archetypes)

| Event | SFX Kind | Character |
| --- | --- | --- |
| Scene cut / card swap | `slide` / `whoosh_soft` | Warm filtered air sweep (`0.25–0.44s`) |
| Focus-blur dissolve | `blur_fade` | Gentle soft swell + airy exhale |
| Wipe / highlighter sweep | `wipe` | Crisp rising shimmer swish |
| Zoom / numeral slam | `zoom` / `focus_pop` | Low punchy sub-impact + tiny harmonic |
| Card / chat bubble enter | `pop` | Short soft bubble pop (`40–90ms`) |
| Typewriter keystroke | `tick` | Subtle damped mechanical key tick |
| Red `×` slash stamp | `slash` | Crisp short percussive brush/stamp |
| Checkmark / `LISTED ✓` / quiz right | `chime` | Clean short muted chime (`80–180ms`) |
