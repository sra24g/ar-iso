# styles.md — Faceless Animated Infographic Shorts Style

> Purpose: give this file to any AI video/animation tool or coding agent and it must
> reproduce this exact editing style professionally, scene by scene, without asking
> questions. The style was reverse-engineered from six reference Shorts analysed on
> 2026-12-24 (same channel template in all six). Copy the *style system*, never the
> reference channel's words, mascot, name, or watermark.

## 0. Non-negotiable rules

1. Vertical video, **1080 × 1920**, 30 fps (60 fps if the renderer supports it cleanly).
2. **Faceless.** No face cam, no talking head, no stock footage. Everything is flat
   2D illustration, UI mockups, app icons, cartoon characters, big numerals.
3. **Nothing is ever static.** Every element is always moving: entrance animation,
   then a slow idle float / parallax drift / subtle scale breathing. A frozen frame
   at any timestamp is a failure.
4. **New visual every 1.5–2.5 seconds.** If a scene runs longer, something inside it
   must change (new element pops in, number counts up, highlight moves, camera pushes).
5. **One idea per scene.** One headline, one central visual metaphor, one caption chunk
   at a time. Never two competing focal points.
6. Motion is **smooth and non-robotic**: ease-out with slight overshoot everywhere,
   no linear motion, no hard stops, no mechanical constant-speed slides.
7. Sound-off friendly: burned-in captions carry the full meaning without audio.
8. Default length for Antuar: **≤ 30 seconds** (3 points). The reference style also
   works at 55–75 s (5 points) — only use the long form when explicitly asked.

## 1. Canvas layout (1080 × 1920, coordinates in px)

Safe margins: 64 px left/right. Keep all text inside x = 64…1016.

| Zone | Position | Contents |
|---|---|---|
| Chapter pill | top-left, y ≈ 72 | Numbered pill, e.g. `01 · মূল কথা` |
| Channel bug | top-right, y ≈ 72 | Channel name (small caps, 2 lines) + round avatar |
| Progress bar | y ≈ 150, full width minus margins | Segmented bar, one segment per chapter |
| Headline | y ≈ 210–470, centered | 1–3 lines, huge type, one highlighted word |
| Central visual | y ≈ 520–1420, centered | One illustrated metaphor / mockup / diagram |
| Watermark | y ≈ 1470, centered | Small `@handle`, low opacity |
| Caption pill | y ≈ 1530–1660, centered | Black rounded pill, short phrase chunk |
| Ghost word | bottom, y ≈ 1700–1920 | Oversized faint watermark word, cropped by frame edge |

The bottom 240 px must stay free of essential content (platform UI overlays it);
only the ghost word may live there.

## 2. Background system

- Base: warm off-white / cream `#F7F3EA` (Antuar variant: clean white `#FFFFFF`).
- Overlay: faint dotted grid across the whole frame (dots ≈ 4 px, spacing ≈ 36 px,
  opacity 6–10%). The grid is the texture that makes flat scenes feel designed.
- Ghost word: one huge bold word related to the scene, uppercase, same hue as the
  scene background but 6–10% darker, positioned at the bottom and cropped by the
  frame edge, drifting very slowly sideways (parallax layer 1).
- **Per-chapter background color flip:** each chapter gets its own background tint,
  so a cut reads as a full color change. Reference palette rotates cream, soft pink
  `#F6C6C6`, sky blue `#CDE4F7`, peach/orange `#FAD9B8`, mint green `#CFEBD8`,
  pale yellow `#F7EBC3`.
- **Antuar palette (default for his channel):** white base with blue `#1D6FE0`
  (trust/focus), green `#1FA866` (growth/correct), orange `#F5821F` (energy/CTA).
  Chapter tints are pale washes of those three on white:
  `#E3EEFC`, `#E2F4EA`, `#FDEBD9`, rotating blue → green → orange → white.

## 3. Typography

- Headline font: heavy geometric sans (e.g. Inter ExtraBold / Hind Siliguri Bold for
  Bangla), tight line-height (1.05), letter-spacing −1%.
- Mixed-style headline: most words in the heavy sans; **one word in italic serif**
  (e.g. Playfair Display Italic / Noto Serif Bengali Italic feel) for contrast.
- One keyword per headline gets a **marker highlight**: a colored rounded rectangle
  swipe behind the word (blue/green/orange at 35–50% opacity, or solid pastel),
  slightly rotated (−1°), animated as a left-to-right wipe.
- Headline size: 92–128 px depending on line count. Never smaller than 84 px.
- Chapter pill text: 30 px, bold, letter-spacing +8%, uppercase for Latin.
- Caption pill text: 44–52 px, bold, white on near-black `#111111`.
- Numbers are heroes: when a number is the point, set it at 220–420 px.

## 4. Fixed UI components (identical in every scene)

### 4.1 Chapter pill
- Rounded-full pill, white fill, 2 px dark outline, soft shadow.
- Left: filled circle (blue/green/orange per chapter) with the chapter number in
  white bold. Right: chapter label, e.g. `03 · সেটআপ`.
- Animates in with a small pop (scale 0.8 → 1.04 → 1) at scene start; the number
  flips with a quick vertical roll when the chapter changes.

### 4.2 Progress bar
- Segmented: one segment per chapter, 8 px tall, 10 px gaps, rounded ends.
- Completed segments: solid dark. Current segment: fills left-to-right in the
  chapter color, synced to scene progress. Upcoming: 15% opacity.
- This bar is a retention device — it must always be visible and always moving.

### 4.3 Channel bug
- Top-right: channel name in two small-caps lines + circular avatar, 64 px.
- Static position, gentle idle float (±4 px, 4 s cycle). Never covers the headline.

### 4.4 Caption pill
- Black rounded-full pill, centered, padding 18 × 36 px, soft shadow.
- Text: 2–5 words per chunk, synced to the voiceover phrase.
- The key word is **underlined with a colored stroke** (chapter color, 6 px,
  rounded) that draws itself in as the word is spoken.
- Chunk change animation: old chunk slides up + fades out (120 ms), new chunk
  slides up + fades in with slight overshoot (220 ms). Never a hard cut.

### 4.5 Watermark
- `@handle` in 28 px, 45% opacity, directly above the caption pill, centered.

## 5. Central visual language

Build every scene around ONE of these metaphor types:

1. **Phone mockup** — rounded-rect phone, thin dark outline, simple UI inside
   (lock screen, app screen, chat, form). Cartoon characters peek from behind it.
2. **Icon diagram** — app icons in rounded squares wired with curved connector
   lines into one central node (logo/mascot/character).
3. **Price / number card** — white card, big price or statistic, small caption
   chips stuck on its corners at slight rotations (`CODING`, `RESEARCH` style tags).
4. **Leaderboard / ranking** — stacked rows, rank number, name, score bar,
   smiley/frowny face at the end of each row.
5. **Cartoon characters** — simple flat people with one emotion each
   (confused + question marks, happy, shocked), used as reaction punctuation.
6. **Big numeral / flip card** — one giant number or version card filling the frame.
7. **Split comparison** — frame split into two color halves, one logo/word per half.
8. **Floating chips** — small labeled pills orbiting a central logo, naming
   use-cases, savings, or features; each chip pops in staggered.
9. **Product parade** — repeated product shapes (cans, boxes, cards) in a row or
   arc, bouncing in staggered, brand word repeated as background pattern.

Style of illustration: flat fills, 3–4 px dark outlines where needed, soft drop
shadows (blur 24 px, opacity 12%), no gradients except inside phone screens and
highlight swipes. Keep every shape code-drawn (SVG/CSS/canvas) so it stays crisp.

## 6. Animation system (the heart of the style)

### 6.1 Easing
- Default entrance: `cubic-bezier(0.22, 1.2, 0.36, 1)` — ease-out with slight
  overshoot. Duration 380–550 ms.
- Exits: `cubic-bezier(0.5, 0, 0.75, 0)`, 200–280 ms, fade + slide/scale down.
- Idle motion: sine-based, never linear. Float amplitude 6–12 px, period 3–5 s,
  each element phase-offset so nothing moves in sync (sync = robotic).
- **Banned:** linear easing, constant-speed pans, hard cuts inside a scene,
  elements stopping dead after entering.

### 6.2 Headline animation
- Words stagger in one by one: slide-up 40 px + fade + blur-to-sharp
  (blur 12 px → 0), 60–90 ms stagger between words.
- The highlighted word's marker swipe wipes in after the word lands (250 ms).
- The italic serif word enters last, with a tiny rotation settle (−2° → 0°).

### 6.3 Camera
- Slow parallax push-in per scene: scale 1.00 → 1.06 over the scene duration,
  with 3 depth layers moving at different rates (ghost word slowest, central
  visual medium, foreground chips fastest). Never a flat zoom of the whole frame.
- On chapter change: quick 180 ms push + background color flip; elements of the
  old scene exit upward, new scene elements stagger in from below.

### 6.4 Element entrances
- Cards/mockups: rise 60 px + scale 0.92 → 1 + fade, overshoot settle.
- Icons/chips: pop scale 0 → 1.12 → 1, staggered 70–110 ms apart, slight
  random rotation (−3°…+3°) that settles to 0° (chips keep −2°…+2° final tilt).
- Connector lines: stroke draws itself (path length animation, 500–700 ms),
  then a small dot travels along the line to the central node.
- Numbers: count up with ease-out over 600–900 ms, last digit overshoots by
  rolling one extra step and settling back.
- Question marks / stars / sparkles: pop in with rotation, then gentle wobble.
- Stamps (`FAIL`, `FREE`, `সত্যি`): slam in scale 1.6 → 1 with rotation −8°,
  160 ms, plus a tiny frame shake (2–3 px, 120 ms) and a soft thud if audio allows.

### 6.5 Caption sync
- Caption chunk appears exactly on its voiceover phrase start.
- Key-word underline draws in over the spoken duration of that word.
- If no voiceover timing is available, estimate 2.2 words/second and chunk evenly.

### 6.6 Transitions between chapters
- Background tint flips (crossfade 200 ms) while content swaps — the color flip
  IS the transition. No wipes, no slides of the whole frame, no fade to black.
- Chapter pill number rolls, progress segment completes with a small pulse.

## 7. Script structure (what the edit must serve)

### 30-second form (Antuar default)
- **0–3 s Hook:** one breath — a question, a fear, or a number promise.
  Headline = the hook. Central visual = the object of the hook.
- **3–24 s Three points:** exactly 3 numbered chapters, ~7 s each.
  Each point = one scene, one metaphor, one named benefit or payer/result.
- **24–27 s Thesis:** one memorable line, big type, minimal visual.
- **27–30 s CTA:** ONE action only — comment answer OR save OR follow. Never two.

### 60-second form (reference length, only when asked)
- Hook 0–4 s → five points (or fear → relief → twist arc) → thesis → question CTA
  + follow CTA.

### Genre wheel (rotate topics, keep the same skin)
1. Money/skill listicle — numbered ideas, each names who pays.
2. Fear-fact — scary question → reassurance → twist (the real risk) → advice.
3. Comparison explainer — "X tells, Y does" one-line contrast, widening scope.
4. News — launch/number lead → proof numbers → price/free angle → big question.
5. Tool tutorial — promise → 3 numbered steps → concrete saved time/money on screen.
6. Skill giveaway — teach a monetizable skill, put the reusable prompt/recipe in
   the description so viewers save the video. (This was the breakout format:
   ~10–35× the views of the others.)

### Voice
- Warm, human, conversational. Short sentences, one idea per breath.
- Numbers are spoken AND shown huge at the same moment.
- First line is spoken fast and confident; no intro, no greeting, no channel name.

## 8. Audio (when the renderer supports it)

- Voiceover sits on top; music bed at −22 to −26 LUFS under voice, upbeat,
  minimal, loopable. Duck music −4 dB under speech automatically.
- Micro-SFX, subtle: pop on chip/icon entrances, soft whoosh on chapter flips,
  tick on number count-up, thud on stamps. Never louder than the voice.
- Final loudness ≈ −14 LUFS integrated, true peak ≤ −1 dBTP.

## 9. Render specification

- 1080 × 1920, 30 fps, H.264, CRF 17–19 (or ≥ 12 Mbps), AAC 192 kbps.
- All text rendered as vector/sharp layers — no pre-rasterised text images.
- Export a poster frame (the hook scene at its most complete moment) as thumbnail.
- File name: `YYYY-MM-DD-topic-slug.mp4`.

## 10. Quality gate (check before delivering)

- [ ] First frame already shows the hook headline (no blank/logo intro).
- [ ] Chapter pill + progress bar visible and correct in every scene.
- [ ] Caption pill present, synced, key word underlined, never covering the visual.
- [ ] Background tint changes every chapter; dotted grid + ghost word present.
- [ ] Something moves in every 0.5 s window; no frozen element anywhere.
- [ ] New visual information at least every 2.5 s.
- [ ] Headline has mixed sans/serif + one marker highlight per scene.
- [ ] All easing is ease-out/overshoot; zero linear motion.
- [ ] Text inside safe margins; bottom 240 px free of essential content.
- [ ] Duration within the requested limit; CTA is single and clear.
- [ ] No copied words, mascot, name, or watermark from any reference channel.
- [ ] Every number/claim in the script is verified before it is stated.

## 11. Master prompt (paste this to an AI video/coding agent)

```text
Create a faceless animated infographic Short, 1080x1920, 30fps, max 30 seconds,
in this exact style:

LAYOUT: warm off-white background with a faint dotted grid and a huge faint ghost
word cropped at the bottom edge. Top-left: a numbered chapter pill ("01 · LABEL")
with a colored number circle. Top-right: channel name + round avatar. Under them:
a segmented progress bar, one segment per chapter, current segment filling in the
chapter color. Center-top: a huge headline (heavy bold sans, one word in italic
serif, one keyword with a colored marker-highlight swipe). Center: ONE flat 2D
illustrated metaphor (phone mockup / app-icon diagram / price card / leaderboard /
cartoon characters / giant number / floating chips). Bottom: a black rounded
caption pill with 2-5 white bold words, key word underlined in the chapter color,
small @handle watermark just above it.

COLORS: white base; blue #1D6FE0, green #1FA866, orange #F5821F. Each chapter
flips the background to a pale wash of blue, green, or orange in rotation.

ANIMATION: nothing is ever static. Words stagger in with slide-up + fade +
blur-to-sharp, 70ms apart. Cards rise and settle with ease-out overshoot
(cubic-bezier(0.22,1.2,0.36,1)). Icons and chips pop in staggered with slight
rotation. Connector lines draw themselves, then a dot travels along them.
Numbers count up with ease-out. Slow parallax push-in with 3 depth layers,
never a flat zoom, never linear motion. Idle float on everything, phase-offset.
Chapter change = background color flip + content swap, no wipes. New visual
every 1.5-2.5 seconds.

SCRIPT: 0-3s hook (question/fear/number promise, one breath). 3-24s exactly
three numbered points, one scene each, each naming a concrete benefit.
24-27s one-line thesis in huge type. 27-30s ONE call to action.
Voice: warm human Bangla, short sentences, numbers spoken and shown huge.
Captions burned in, synced phrase by phrase.

Topic: <WRITE TOPIC HERE>
Hook line: <WRITE HOOK HERE>
Point 1 / 2 / 3: <WRITE POINTS HERE>
CTA: <comment / save / follow>
```

## 12. Scene plan format (fill one row per scene before rendering)

```json
{
  "scene": 1,
  "chapter": "01 · হুক",
  "time": "0.0-3.0s",
  "bg": "#E3EEFC",
  "headline": "ফোন স্লো? {৫টা} সেটিং বদলাও",
  "highlight_word": "৫টা",
  "visual": "phone mockup, settings gears orbiting, confused cartoon user",
  "caption_chunks": ["ফোন স্লো?", "নতুন ফোন কেনার আগে", "এই ৫টা সেটিং বদলাও"],
  "voice_line": "ফোন স্লো? নতুন ফোন কেনার আগে এই পাঁচটা সেটিং বদলাও।",
  "motion_notes": "headline stagger, phone rises, gears pop staggered, parallax push"
}
```

Rules for the plan: `{word}` marks the marker highlight; every scene must name its
visual metaphor type from section 5; caption chunks must cover the voice line
exactly; scene durations must sum to the target length.

## 13. What NOT to do

- No face cam, no stock video, no 3D renders, no photorealistic AI imagery.
- No intro logo animation, no "welcome to my channel", no end screen longer than 1 s.
- No more than one headline, one metaphor, or one CTA per scene/video.
- No tiny text: if it is smaller than 28 px at 1080 wide, delete it.
- No linear easing, no frozen frames, no synchronized idle motion.
- No copying a reference video's script, phrases, mascot, or layout proportions
  exactly — same style system, original words and drawings.
- No unverified claims or numbers, however good they sound.
