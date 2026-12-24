# group-b-styles.md — "ar-b" Dark Tutorial Shorts Style
## বাংলা সারসংক্ষেপ (Antuar-এর জন্য)
এই স্টাইলটা হিন্দি AI-টুল টিউটোরিয়াল Shorts থেকে নেওয়া। মূল চেহারা: গাঢ়
কালো-বাদামি পটভূমি, মাঝখানে কমলা আলোর আভা, বড় সাদা+কমলা হেডলাইন,
মাঝখানে টুলের নকল স্ক্রিন (ব্রাউজার জানালা, বাটন, কার্সর), নিচে ছোট
রোবট মাসকট আর সোশ্যাল হ্যান্ডেলের পিল। মুখ দেখানো হয় না। প্রতিটা ভিডিও
একটা সমস্যা বা লোভনীয় দাবি দিয়ে শুরু, তারপর ধাপে ধাপে সেটআপ, শেষে
সবুজ টিক চিহ্ন আর "কমেন্টে এই শব্দটা লেখো, গাইড পাবে" ধরনের CTA।
Antuar-এর জন্য বদল: ভাষা হবে সহজ বাংলা, সময় সর্বোচ্চ ৩০ সেকেন্ড,
রঙ সাদা+নীল+সবুজ+কমলা (হালকা সংস্করণ) অথবা গাঢ় সংস্করণে কমলা প্রধান,
মোশন মসৃণ ও মানুষের মতো, ভয়েস একটানা এক টেকে। "ফ্রি/১০ গুণ" জাতীয়
দাবি যাচাই ছাড়া বলা যাবে না।

> Purpose: give this file to any AI video/animation tool or coding agent and it
> must reproduce this style system professionally, scene by scene, without
> asking questions. Copy the *system*, never the source channel's words,
> mascot drawing, name, handle, or footage.

## Evidence base (read before trusting any line below)
- Source: channel **ebookwithrahull** (https://www.youtube.com/@ebookwithrahull),
  Hindi/Hinglish AI-tool tutorials. Analysed 2026-12-25.
- Method: `pip install --user yt-dlp` failed (PEP 668 externally-managed
  environment), so no frame sampling from video files and no audio was heard.
  Evidence = vertical poster frames (`oardefault.jpg`, 720×1280–1080×1920)
  for all 10, storyboard stills (`1.jpg`–`3.jpg`, 120×90) for all 10,
  oEmbed titles, and watch-page metadata (duration, views, description).
- Labels used below: **[verified]** = seen in frames/metadata,
  **[inferred]** = strongly implied by stills, **[unverified]** = not
  observable with this method (voice timbre, music, SFX, exact cut timing,
  caption word-sync). No caption tracks were discoverable on the watch pages.

| # | Video ID | Title (packaging, shortened) | Length | Views* |
|---|---|---|---|---|
| 1 | 6pdy19EZEwA | Claude Ab YouTube Chalayega?! | 78 s | 11,623 |
| 2 | OLZO8wvmOa4 | Claude AI se YouTube ka kaam 10x aasan | 86 s | 120,492 |
| 3 | 8l5te99RpoE | Claude Code App + Free AI Models Setup | 71 s | 7,017 |
| 4 | _Ad0Hhxmh5c | Claude Ki Limit Khatam… Ye 2 Free Tools | 93 s | 5,387 |
| 5 | YT2ElhmD-So | Phone Se 3D Cartoon Reel Banao | 47 s | 4,149 |
| 6 | aoufscxI_RY | AI Se Animated Reel… No Face, No Editing | 68 s | 42,039 |
| 7 | uaF6et-36LQ | ChatGPT se Exam ke Important Questions | 58 s | 25,568 |
| 8 | ifOf_FcaFvE | ChatGPT ko Instagram se Connect karo (6 Steps) | 71 s | 8,284 |
| 9 | 3IrVM4bY8yw | Instagram Suspended? Delete Hone Se Pehle… | 107 s | 3,880 |
| 10 | zWXNII0UpYg | Goodbye Jarvis! FREE AI Assistant ULTRON | 69 s | 5,695 |

\*Views/durations as fetched 2026-12-25; they will drift. Uploads cluster
2026-12-14…23, roughly one per day **[verified]**.

## 0. Non-negotiable rules
1. Vertical **1080 × 1920**, 30 fps (60 if clean). **[verified format]**
2. **Faceless.** No face cam, no talking head. A small robot mascot and/or
   flat cartoon characters carry the personality. **[verified]**
3. **Dark stage, one glow.** Near-black warm background, a soft orange radial
   glow low-center behind the mascot, faint grid lines, floating particles,
   coins/sparkles. The frame must never look flat-black. **[verified]**
4. **One job per scene:** one headline, one recreated tool screen or metaphor,
   one caption line. Tutorial steps are numbered on screen. **[verified]**
5. **Show the tool, don't film it.** Screens are *recreated UI mockups*
   (browser window, search bar, download button, cursor arrow), not raw
   screen recordings — cleaner, bigger, readable at phone size. **[inferred
   from simplified, perfectly composed UI in stills]**
6. Motion smooth and non-robotic: ease-out with slight overshoot, idle float
   on mascot/icons, nothing frozen, no linear slides. **[inferred]**
7. Sound-off friendly: burned-in captions + giant headline carry the meaning.
8. Antuar default: **≤ 30 s, Bangla script, one continuous voiceover take.**
   Source videos run 47–107 s **[verified]** — compress, never stretch:
   3 steps maximum on screen (group 6 micro-steps into 3).
9. **No unverified claims.** Source packaging leans on "FREE", "10x",
   "No Editing" while descriptions quietly add limits (paid plan needed,
   free-tier limits, no guarantee) **[verified pattern]**. ar-b keeps the
   energy, drops the bait: say the limit in the video, not only below it.

## 1. Canvas layout (1080 × 1920, coordinates in px)
Safe margins: 56 px left/right; text inside x = 56…1024. Zones measured from
poster frames, scaled to 1080 × 1920 **[verified proportions]**.

| Zone | Position | Contents |
|---|---|---|
| Chapter label | top-left, y ≈ 56–96 | Small caps label, e.g. `STEP 01`, `SECRET METHOD` pill |
| Progress dashes | top-center/right, y ≈ 48–72 | 5–7 short rounded dashes, done = orange, todo = grey |
| Headline | y ≈ 120–470, left or center | 1–2 lines, huge caps, white + orange/yellow word |
| Tool screen / metaphor | y ≈ 500–1180, centered | Browser/app mockup card, icons, diagram, cartoon scene |
| Caption line | y ≈ 1200–1420, centered | 1–2 lines, keyword in orange; optional small second-script line |
| Mascot | y ≈ 1430–1760, center | Small robot, arms up/waving, idle bob; side icon chips float |
| Handle pill | y ≈ 1780–1880, centered | Black pill: platform icons + `@handle` |

Bottom ~120 px overlaps platform UI — only the handle pill may sit there, and
it must stay readable if partially covered. Keep captions above y = 1450.

## 2. Background system
- Base: warm near-black `#120A06`–`#1E110A` (sampled dominant colors across
  all 10 posters) **[verified]**. Danger/rescue topics shift to deep red-black
  `#1A0505` (video 9) **[verified]**.
- Glow: radial orange `#F5821F` at 25–45% opacity, centered ≈ (540, 1500),
  radius ≈ 700 px, behind mascot; a fainter second glow behind the headline.
- Grid: thin lines every ≈ 90 px, white/orange at 4–7% opacity **[verified]**.
- Particles: 20–40 tiny dots/sparkles/coins drifting upward slowly, plus
  2–4 floating 3D-ish cubes or icon chips at the edges **[verified stills;
  drift inferred]**.
- **Antuar light skin (default for his channel):** white `#FFFFFF` base,
  pale blue wash `#E3EEFC` or pale orange `#FDEBD9` instead of black, glow
  becomes a soft blue/orange halo, grid in blue at 6%. Blue `#1D6FE0` =
  trust/steps, green `#1FA866` = done/correct, orange `#F5821F` = hook/CTA.
  Use the dark skin only when Antuar asks for the "ar-b dark" look.
- Scene change = glow color or background tint shift (orange → green on
  success, red on danger), never a plain cut to identical black. **[inferred]**

## 3. Typography
- Headline: extra-bold geometric sans, ALL CAPS for Latin tool names,
  110–170 px, line-height 1.02. Two-tone: line/word 1 white, key word
  orange `#FF7A1A` or yellow `#FFC61A`. **[verified]**
- Highlight box variant: key phrase inside a solid orange/yellow rounded
  rectangle, black text, slight −1° tilt (e.g. a "CONNECTED!"-style stamp).
  **[verified]**
- Bangla adaptation: Hind Siliguri Bold / Noto Sans Bengali ExtraBold,
  96–140 px; tool names stay in Latin caps inside the Bangla line
  (e.g. `Claude দিয়ে {YouTube} চালাও`). One highlighted word per headline.
- Chapter label: 34–40 px bold, letter-spacing +10%, grey-white or orange.
- Caption: 52–64 px bold white, keyword orange/yellow; optional second line
  36–40 px at 75% opacity. Source uses Roman Hinglish + smaller Devanagari
  under it **[verified]**; ar-b uses Bangla script only (English tool names
  inline) — one script, no duplication.
- Numbers/prices are heroes: 160–260 px, with coin/sparkle burst. A price-
  shock card (big red amount) is a recurring hook device **[verified]**.

## 4. Fixed UI components (identical in every scene)
### 4.1 Progress dashes
- 5–7 dashes, each ≈ 54 × 14 px, 16 px gaps, rounded. Completed/current =
  orange (current pulses gently), upcoming = `#3A3A3A`. **[verified]**
- One dash per chapter/step; the viewer always knows how much is left.

### 4.2 Step / chapter label
- Top-left small caps: `STEP 01`, `STEP 3/3`, or a topic tag pill with a dot
  (`● SECRET METHOD` style). Number flips/rolls on change. **[verified]**

### 4.3 Mascot (original drawing — never copy the source robot)
- Small rounded robot ≈ 300 × 380 px at bottom-center, antennae, simple
  expressive face (surprised O mouth, happy, worried), arms raised.
- Idle bob ±8 px, 3.5 s sine; expression changes per scene emotion:
  shock at hook, pointing during steps, celebrating at the green check.
- In Antuar light skin the mascot is blue-bodied with orange accents.
- The mascot is punctuation, not presenter: it never covers captions.

### 4.4 Handle pill
- Black (dark skin) / white with outline (light skin) rounded-full pill,
  platform icons + `@handle`, ≈ 64 px tall, bottom-center. **[verified]**
- Antuar version: his own handle only; icons only for platforms he posts on.

### 4.5 Caption block
- Centered, no background pill in most scenes (text sits on the glow);
  keyword colored, rest white. 4–9 words per chunk, 1–2 lines. **[verified]**
- Chunk change: slide-up 24 px + fade, 200 ms, slight overshoot; keyword
  pops scale 1 → 1.08 → 1 as spoken. **[inferred]**
- Word-by-word karaoke timing is **[unverified]** in source; ar-b syncs
  chunk-by-chunk to the voiceover phrase, keyword timed to its spoken word.

## 5. Central visual language
Build each scene around ONE of these **[all verified in stills]**:

1. **Recreated browser window** — traffic-light dots, URL pill, search bar
   with typed query, one big orange action button, cursor arrow hovering it.
2. **App-connect diagram** — two app icons, dotted line between them, green
   check badge in the middle, stamp word below ("CONNECTED!" pattern).
3. **Step flow icons** — 3 icon squares joined by dashed arrows
   (search → download → terminal), labels under each.
4. **Score/percentage rows** — dark teal rows: topic, %, green check;
   used for "important topics / probability" style proof.
5. **A/B/C test cards** — 3 thumbnail cards with labels and 0% counters
   that count up (test-and-compare scene).
6. **Toggle / install card** — feature name + green ON switch + big green
   check circle + row of result thumbnails underneath.
7. **Cartoon dialogue scene** — 2 flat characters (cap, simple bodies),
   speech bubble with a long rambling message vs a one-line reply;
   battery/token meter at the side for "limit" topics.
8. **Story-frame card** — a colorful 2D cartoon scene inside a rounded
   frame (the output being promised), headline under it.
9. **Success burst** — giant green check circle + confetti pieces on dark
   red/black; the payoff frame before CTA.
10. **Masked secret card** — API-key style card with `nvapi-••` masking;
    never show a real key, password, or personal data on screen.

Illustration style: flat fills, soft glow shadows, 2–3 px outlines on cards,
rounded corners 24–40 px. Everything code-drawn (SVG/CSS/canvas), crisp.

## 6. Animation system
### 6.1 Easing
- Entrances: `cubic-bezier(0.22, 1.2, 0.36, 1)`, 380–550 ms.
- Exits: `cubic-bezier(0.5, 0, 0.75, 0)`, 200–280 ms.
- Idle: sine float 6–12 px, 3–5 s period, phase-offset per element.
- **Banned:** linear motion, frozen frames, synchronized bobbing. [inferred
  system, consistent with Antuar's smooth-motion rule]

### 6.2 Headline & stamps
- Words stagger in slide-up + fade + blur-to-sharp, 60–90 ms apart;
  orange word lands last with a tiny scale overshoot.
- Stamp words (highlight box) slam scale 1.5 → 1, −2° tilt, 180 ms,
  plus 2 px frame shake and a sparkle burst.

### 6.3 Tool-screen choreography (the tutorial heartbeat)
- Card rises + settles; search text types in (30–45 ms/char); cursor glides
  on a curved path to the button (never straight-line constant speed);
  button presses (scale 0.96) with a ripple; progress line under the card
  fills; result/check pops. One action per 1.5–2.5 s. **[inferred from
  cursor/button/progress states frozen in stills]**
- Dashed connector lines draw themselves, then a dot travels the path.
- Percentages and counters count up ease-out over 600–900 ms.
- Zoom/punch-in: slow push scale 1.00 → 1.07 per scene on the card layer
  only; quick 150 ms punch on the button/check moment. No whole-frame zoom.

### 6.4 Transitions
- Glow/tint shift + content swap; progress dash fills; step label rolls.
- Success scene: confetti burst + green glow replaces orange.
- No wipes, no fade-to-black, no logo intro. First frame = hook.

## 7. Script structure (what the edit must serve)
Source pattern **[verified from titles/descriptions/stills]**: shock or
promise title → pain point → numbered setup steps → result proof (check,
connected stamp, output thumbnails) → comment-keyword CTA for a PDF/guide
(9 of 10 videos) + subscribe ask. Source length 47–107 s; ar-b compresses:

### 30-second ar-b form (Antuar default)
- **0–3 s Hook:** one breath — fear, price shock, or bold promise.
  Headline = hook; visual = the tool/output; mascot shocked.
- **3–6 s Proof/promise:** show the end result first (connected stamp,
  output reel, score rows) so the steps feel worth it.
- **6–24 s Three steps:** `STEP 01/02/03`, ~6 s each, one recreated screen
  per step, cursor performs the action, caption names it in Bangla.
- **24–27 s Result:** green check burst + one-line payoff + honest limit
  ("ফ্রি প্ল্যানে সীমা আছে" when true).
- **27–30 s CTA:** ONE action — comment keyword for the guide/prompt,
  OR follow. Never both at full volume; keyword wins for tutorials.

### Voice & language
- Source: Hindi/Hinglish, Roman-script headlines/captions, Devanagari
  sub-line, English tool vocabulary **[verified]**. Voice timbre, pace and
  whether it is human or TTS: **[unverified]** (no audio access).
- ar-b: warm human Bangla, short sentences, one idea per breath, English
  tool names pronounced naturally inside Bangla. **One continuous take**,
  never segment-by-segment. First line fast and confident, no greeting.
- Numbers spoken AND shown huge at the same moment.

### Retention devices [verified/inferred]
- Progress dashes + step numbers (open loop: "step 3 is the trick").
- Result shown early, method withheld; "secret method" tag pill.
- Price/limit pain in first seconds; green-check payoff withheld to ~80%.
- Comment keyword = guide magnet; pinned-comment variant for rescue topics.
- Daily cadence, same template: viewers learn the skin, only topic changes.

## 8. Audio (when the renderer supports it)
- Source music/SFX: **[unverified]** — nothing was heard; do not claim a
  track or style. Assume only that captions carry meaning sound-off.
- ar-b: voiceover on top, one continuous take; music bed −22 to −26 LUFS
  under voice, ducked −4 dB; subtle pops on stamps/checks, whoosh on step
  change, click on button press, coin tick on counters — never above voice.
- Final loudness ≈ −14 LUFS integrated, true peak ≤ −1 dBTP.

## 9. Packaging: title & thumbnail
- Title formula **[verified]**: emoji opener (🤯/😱) + Hinglish promise with
  caps keyword (FREE, ULTRON) + number or multiplier (2 tools, 6 steps, 10x)
  + `?!` or `!` + `#Shorts` + 2–3 hashtags. Question titles for fear topics.
- Poster/thumbnail = a mid-video payoff frame (headline + tool card +
  mascot), not a separate design **[verified: poster frames are scenes]**.
- ar-b Bangla title: one emoji max, Bangla promise + English tool name +
  honest number, e.g. `Claude দিয়ে YouTube-এর কাজ? ৩ ধাপে সেটআপ 🤖`.
  No "10x/free/unlimited" unless tested and stated with its limit.
- Description: 3 checkmark lines of what is inside, the honest limit line,
  comment-keyword line, 3–5 hashtags. (Source does this **[verified]** —
  keep it, and move the limit into the video too.)

## 10. Render specification
- 1080 × 1920, 30 fps, H.264, CRF 17–19 (≥ 12 Mbps), AAC 192 kbps.
- Text as sharp vector layers; recreated UI at 2× then downscaled.
- Export the payoff frame (green check / connected stamp) as poster.
- File name: `YYYY-MM-DD-topic-slug.mp4`. Duration ≤ 30 s for Antuar.

## 11. Quality gate (check before delivering)
- [ ] First frame already shows hook headline + tool/output (no intro).
- [ ] Progress dashes + step label correct in every scene.
- [ ] Captions Bangla, synced chunk-by-chunk, keyword colored, readable.
- [ ] Mascot present, expressive, never covering captions; original drawing.
- [ ] Tool screens recreated and legible; cursor action in every step scene.
- [ ] Something moves in every 0.5 s window; new visual every ≤ 2.5 s.
- [ ] All easing ease-out/overshoot; zero linear motion; idle phase-offset.
- [ ] Glow/grid/particles present (dark) or wash/halo present (light skin).
- [ ] ≤ 30 s; exactly 3 steps; one CTA (comment keyword or follow).
- [ ] Every claim verified; free/limit conditions stated in-video.
- [ ] No real API keys, passwords, or personal data visible on any card.
- [ ] No copied words, mascot, handle, or footage from the source channel.

## 12. Master prompt (paste this to an AI video/coding agent)
```text
Create a faceless AI-tool tutorial Short, 1080x1920, 30fps, max 30 seconds,
in the "ar-b" style:

LOOK: dark warm near-black background (#160D07) with a soft orange radial
glow low-center, faint grid lines, drifting sparkle particles. (Light skin
option: white background, pale blue/orange wash, blue #1D6FE0, green
#1FA866, orange #F5821F.) Top-left: small caps step label ("STEP 01").
Top: segmented progress dashes, done = orange. Huge two-tone headline
(white + orange key word, or key phrase in an orange highlight box).
Center: ONE recreated tool screen (browser window with URL pill, typed
search, big orange button, cursor arrow) or app-connect diagram or score
rows. Below: bold caption line, keyword in orange. Bottom-center: a small
original robot mascot with changing expressions and idle bob; black handle
pill with platform icons + @handle at the very bottom.

ANIMATION: nothing static. Headline words stagger in slide-up + blur-to-
sharp. Cards rise with ease-out overshoot cubic-bezier(0.22,1.2,0.36,1).
Search text types in, cursor glides on a curve and clicks the button,
dashed lines draw themselves, counters count up, stamps slam in with a
sparkle burst, green check + confetti on success. Slow push-in on the card
layer only. No linear motion, no frozen frames, new visual every 1.5-2.5s.

SCRIPT (Bangla, one continuous voiceover take): 0-3s hook (fear/price/
promise, one breath). 3-6s show the end result. 6-24s exactly three
numbered steps, one recreated screen each. 24-27s green-check payoff plus
the honest limit. 27-30s ONE call to action: comment a keyword for the
guide, or follow. Captions burned in Bangla, keyword colored, synced by
phrase. No unverified "free/10x/unlimited" claims.

Topic: <WRITE TOPIC HERE>
Hook line: <WRITE HOOK HERE>
Step 1 / 2 / 3: <WRITE STEPS HERE>
CTA keyword: <WRITE KEYWORD OR "follow">
Skin: <dark / light>
```

## 13. Scene plan format (fill one row per scene before rendering)
```json
{
  "scene": 2,
  "chapter": "STEP 01",
  "time": "6.0-12.0s",
  "skin": "light",
  "bg": "#E3EEFC",
  "headline": "{Claude} Desktop নামাও",
  "highlight_word": "Claude",
  "visual": "recreated browser window, typed search, orange download button, cursor click",
  "mascot": "pointing up at the card",
  "caption_chunks": ["প্রথমে Google-এ খোঁজো", "Claude Desktop", "তারপর Download চাপো"],
  "voice_line": "প্রথমে Google-এ Claude Desktop খুঁজে Download চাপো।",
  "motion_notes": "card rises, text types, cursor curves to button, click ripple"
}
```

Rules: `{word}` marks the orange/highlight word; every scene names one
visual type from section 5; caption chunks cover the voice line exactly;
scene durations sum to ≤ 30 s; the result/proof scene comes before steps.

## 14. What NOT to do
- No face cam, no raw screen recording with tiny unreadable UI, no stock.
- No copying the source mascot, handle pill text, phrases, or scene order
  shot-for-shot — same system, original words and drawings.
- No "FREE / 10x / unlimited / no editing" bait that the description then
  quietly walks back; if there is a limit or paid plan, say it on screen.
- No more than 3 steps, one headline, one visual, one CTA per video.
- No tiny text under 30 px at 1080 wide; no real keys/passwords on cards.
- No linear easing, frozen frames, logo intro, or end screen over 1 s.
- No Roman-Bangla captions for Antuar: Bangla script, English tool names.
