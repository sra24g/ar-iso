# ar-c — কালো পর্দায় নিয়ন টুল-টিউটোরিয়াল স্টাইল

## Antuar, সহজ কথায় এই স্টাইলটা কী

- এই চ্যানেলের ভিডিওতে মুখ দেখা যায় না। কালো পর্দার মাঝখানে টুলের আসল স্ক্রিন রেকর্ডিং চলে, আর উপরে বড় বড় অক্ষরে একটা করে ছোট বাক্য আসে।
- বাক্যগুলো কথার সঙ্গে সঙ্গে বদলায়। তাই আলাদা ক্যাপশন লাগে না — উপরের বড় লেখাটাই ক্যাপশনের কাজ করে।
- রং মাত্র তিনটা: কালো পটভূমি, নিয়ন সবুজ লেখা, সাদা লেখা। বিপদ বা "না" বোঝাতে লাল আসে।
- গল্পের ছাঁচ একটাই: প্রথমে একটা ধাক্কা দেওয়া কথা, তারপর টুলের নাম, তারপর ধাপে ধাপে স্ক্রিনে প্রমাণ, শেষে "কমেন্টে এই শব্দটা লেখো"।
- ওদের ভিডিও ৪৪–৬৯ সেকেন্ডের। আপনার জন্য এটা ৩০ সেকেন্ডে ছোট করে সাজানো হয়েছে, বাংলা কথায়, একটানা একবারে বলা ভয়েসে।
- সাবধান: ওরা "আনলিমিটেড", "সম্পূর্ণ ফ্রি" জাতীয় বড় দাবি করে। যাচাই না করে এমন দাবি আপনার ভিডিওতে বলা যাবে না।

---

# ar-c styles.md — Dark Neon Screen-Proof Tool Tutorial Shorts

> Purpose: give this file to any AI video/animation tool or coding agent and it
> must reproduce this style system professionally, scene by scene, without
> asking questions. Reverse-engineered 2026-12-25 from 7 Shorts of the channel
> "11Aicode" (Group C). Copy the *style system* only — never their words,
> mascot, name, watermark, footage, or unverified claims.
>
> Evidence key used below: **[V]** verified from frames/metadata/descriptions,
> **[I]** inferred from sampled frames (1 frame / 4 s + first-4 s strips),
> **[U]** unverified (not heard / not measurable). Durations, views and
> loudness were measured; only 1 of 7 auto-caption files could be retrieved
> (the rest hit a rate limit), so speech details rest on that file plus the
> on-screen text visible in every sampled frame.

## Source set [V]

| # | Video ID | Title (shortened) | Length | Views* |
|---|---|---|---|---|
| 1 | JT6vltm_o3g | AI video with Google Flow and Claude | 66 s | 39,269 |
| 2 | WupHmUdLU7M | Claude Video Editing, 3 free GitHub repos | 58 s | 40,418 |
| 3 | k35FPpSCmRw | Unlimited AI videos free, 100/day | 69 s | 16,827 |
| 4 | Jz1iMDAeFIs | Free alternative to paid AI tools | 50 s | 3,700 |
| 5 | Ki-NRIsrIhk | Nano Banana 3 in Gemini | 68 s | 2,340 |
| 6 | 4WJRE5wUsI0 | ChatGPT prompts for learning skills | 68 s | 2,593 |
| 7 | njexi_Cyq9Y | Viral score before posting | 44 s | 2,044 |

\* Views at analysis time. Pattern [V]: the two breakouts (#1, #2, ~40 k) are
"one tool automates a whole job" tutorials; plain tool-news (#5, #7) and
listicles (#4, #6) stayed at 2–4 k. All 7 are 1080 × 1920, 30 fps.

## 0. Non-negotiable rules

1. Vertical **1080 × 1920**, 30 fps. Faceless: no talking head, ever [V].
2. **The screen is the proof.** The centre of the frame is a real screen recording of the tool, a mocked tool dashboard, or the tool's own output (before/after image, generated clip). Never illustrate a claim you could show [V].
3. **Headline = caption.** One short phrase (1–4 words) sits at the top and swaps in sync with the voice, every ~0.7–2.5 s [V/I]. There is no bottom caption track in the source style [V].
4. One idea, one phrase, one screen region at a time. A lime highlight box tells the eye exactly where to look [V].
5. Motion is smooth and non-robotic: ease-out with slight overshoot, slow push-ins on the screen recording, no linear pans, no frozen frames.
6. For Antuar: **≤ 30 s**, Bangla voiceover in **one continuous take**, Bangla on-screen phrases (tool names stay in English letters).
7. Every number and claim ("free", "100/day", "unlimited") must be verified before it is spoken or shown. The source channel's exaggerated-claim packaging is a pattern to recognise, **not** to repeat unverified.

## 1. Canvas layout (1080 × 1920, coordinates in px) [V/I]

Safe margins: 48 px left/right. The frame is deliberately top-heavy; the
lower third is near-empty black so platform UI never covers content.

| Zone | Position | Contents |
|---|---|---|
| Glow | y ≈ 0–420, centred | Soft radial lime glow behind the headline |
| Kinetic headline | y ≈ 110–300, centred | 1–4 huge words, swaps with the voice |
| Proof screen | y ≈ 340–1250, full width | Screen recording / dashboard / output, rounded corners ~24 px |
| Highlight box | inside proof screen | Lime rounded outline on the exact UI element being named |
| Status pill | y ≈ 1180–1280, centred | Small lime pill: result/status (`READY`, `FREE`, count) |
| Mascot (optional) | y ≈ 1420–1780, centre or right | Small B/W cartoon avatar, waves; transitions + CTA only |
| Progress hairline | y ≈ 1790, full width | 3–4 px lime line filling left → right over the whole video |
| Dead zone | y ≈ 1300–1780 | Black, empty except mascot; platform buttons/titles live here |

Variants [V]: a hand holding a phone replaces the proof screen (#7);
a full-bleed before/after image fills the proof zone (#5); an app-icon grid
fills it for listicles (#4, #6). The headline and hairline never move.

## 2. Background and colour system

- **Faithful ar-c (source) [V]:** pure black `#000000` base, one soft radial lime glow at top-centre, no texture, no grid, no per-scene colour flips. The screen recording supplies all other colour.
- Lime/neon green ≈ `#B6F09C`–`#C6FF3D` family (sampled frames: saturated yellow-green) = the keyword, the highlight box, pills, progress line.
- White `#FFFFFF` = neutral headline words. Red/pink ≈ `#FF3B5C` = pain, "no", "paid", blocked, wrong — used sparingly, always as the villain [V].
- **Antuar palette option (default for his channel):** keep the same layout and swap the skin — white `#FFFFFF` base with a soft blue glow, headline keywords in green `#1FA866`, highlight box + pills + progress line in green, villain/paid words in orange `#F5821F`, neutral words near-black `#111111`, blue `#1D6FE0` for tool names and links. Use the black skin only when the proof screen itself is dark and needs the contrast.
- Rule either way: exactly one accent colour carries "look here / good", one warm colour carries "pain / paid / no". Never a third accent.

## 3. Typography

- Headline font: heavy condensed sans, all caps for Latin (Archivo Black / Anton feel [I]); for Bangla use Hind Siliguri Bold, no caps, same weight.
- Size 84–130 px, auto-fit: fewer words = bigger type. One line preferred, two lines maximum, centred, tight line-height (1.0–1.1).
- **Two-tone headline [V]:** neutral words white (or near-black on white), the one keyword lime/green; villain words red/orange. E.g. structure: `NEUTRAL NEUTRAL KEYWORD` — the eye lands on the keyword first.
- Numbers are heroes: counts, scores and prices get the keyword colour and the largest size on screen (`100`, `01`, `80/20`, score `47/100`) [V].
- Status pill text: 34–44 px bold, black text on lime/green, all caps Latin.
- UI micro-labels inside mocked dashboards: 26–34 px mono/grotesk, dimmed — texture only, never essential information.

## 4. Fixed UI components (identical in every scene)

### 4.1 Kinetic headline (the caption system)
- 1–4 words per phrase, swapped on the spoken phrase boundary [V/I].
- Entrance [I]: slide-up ~30 px + fade + slight scale settle (0.96 → 1), 180–260 ms, ease-out overshoot. Exit: fade + slide-up, 120 ms. The swap itself is the rhythm of the edit — never let a phrase sit > 2.5 s.
- Keyword colour is applied per phrase, so colour flashes mark new ideas.

### 4.2 Highlight box
- 4–6 px lime/green rounded outline drawn around the exact button, prompt field, menu item or result being named; draws in (stroke animation, ~300 ms) as the voice names it, holds, then jumps to the next target [V/I].
- Optional cursor arrow glides to the target and clicks (small scale pulse + ripple) when the step is "click this" [V].

### 4.3 Status pill
- Small lime pill under/over the proof screen stating the outcome of the current step: a count, `FREE`, `READY`, a time, a score [V].
- Pops in with overshoot when the step completes; replaced, not stacked.

### 4.4 Progress hairline
- 3–4 px lime/green line at y ≈ 1790 filling across the full width over the video's duration [V]. No segments, no chapter pill — one quiet line.

### 4.5 Mascot and CTA card
- Source: a B/W cartoon avatar (glasses, beard, waving) rises from the bottom at transitions and stays for the CTA [V]. Antuar: use his own simple avatar or none — never copy theirs.
- CTA card [V]: mock comment box with the keyword typed letter by letter, a lime `FOLLOWING ✓` bar, and a bordered box promising the link by DM. Antuar adaptation: type the keyword, show follow/save — promise a DM or link **only** if it will actually be sent; otherwise put the link/prompt in the description and say so.

## 5. Visual language (proof-first)

Build each scene around ONE of these, in this order of preference:

1. **Real screen recording** — the tool's actual UI, cropped to the relevant region, slowly pushing in; highlight box + cursor guide the eye [V].
2. **Mocked dashboard** — a designed fake UI (timeline, waveform, queue, score bars) when the real tool has no visible interface [V, #2].
3. **Output proof** — the generated clip/image playing full-bleed in the proof zone; before/after pairs with an `AFTER` tag [V, #5].
4. **Icon grid / parade** — app logos in rounded squares for lists of tools or skills; `PAID` tags in red on the villains [V, #4, #6].
5. **Number diagram** — waffle grid, bar comparison, score ring: one chart, one number, keyword-coloured [V, #6, #7].
6. **Phone-in-hand** — stock/AI hand holding a phone showing the tool, for mobile-first tools [V, #7].

Illustration style: flat, dark cards (`#141414`–`#1E1E1E`) with hairline
borders and lime accents on black; on the white Antuar skin, white cards,
soft shadow, blue/green/orange accents. No gradients except the top glow
and inside real footage. Screenshots must be legible at phone size — crop
tighter rather than shrinking.

## 6. Animation system

### 6.1 Easing and rhythm
- Default entrance: `cubic-bezier(0.22, 1.2, 0.36, 1)`, 300–500 ms. Exits 160–240 ms ease-in. **Banned:** linear easing, constant-speed pans, frozen frames, synchronised idle motion.
- New visual information every 1.5–3 s [I]: phrase swap, highlight-box jump, zoom step, pill pop, or scene cut. Source pacing is brisk but the screen recording itself often plays continuously under the swaps [V].

### 6.2 Camera on the proof screen
- Slow push-in per step: scale 1.00 → 1.08–1.15 over 3–6 s, easing out; on a new step, a quick 250 ms reframe (pan + zoom) to the next UI region instead of a hard cut where possible [I].
- Typing is shown, not described: prompt text types in with keyword words highlighted lime as they appear [V, #6].

### 6.3 Element entrances
- Cards/dashboards: rise 50 px + scale 0.94 → 1 + fade, overshoot settle.
- Icons/chips: pop 0 → 1.12 → 1, staggered 60–100 ms, tiny rotation settle.
- Stamps (`PAID`, `FREE`, crossed-out logos): slam scale 1.5 → 1, −6°, 150 ms, 2 px frame shake [V/I].
- Checklists: rows tick in one by one, lime check + row highlight [V, #3].
- Confetti/particle burst: small lime/white squares on payoff and CTA moments only, never as decoration elsewhere [V].
- Mascot: rises from bottom edge with a wave loop; exits downward [V/I].

### 6.4 Transitions
- Hard cut on the phrase boundary is the default and reads as energy [I]; soften with a 120 ms headline swap so the cut never feels broken.
- Chapter change (numbered step): big numeral `01`/`02`/`03` + one-word label + `FREE` pill on empty black for ~1 s, then the proof screen [V, #2].
- No wipes, no fade-to-black, no logo intro. First frame = hook already up.

## 7. Script structure (what the edit must serve)

### Source skeleton, 44–69 s [V/I]
1. **Pain/insult hook (0–4 s):** name the viewer's problem as a small humiliation or a too-good promise; proof screen already showing the end result. First headline = the tool or the pain, nothing else.
2. **Reveal (4–10 s):** the tool/repo/site name, one line on what it replaces (paid tool, manual work), price angle (`FREE`) stated early.
3. **Numbered proof (10–50 s):** 3 steps or 3 features, each shown on screen in order; escalation beat near the end ("the craziest part") before the final feature.
4. **Payoff recap (50–60 s):** the whole job done, one status pill number.
5. **Keyword CTA (last ~6 s):** comment one keyword + follow, link by DM; comment box types the keyword on screen.

### Antuar 30-second form (default)
- **0–3 s Hook:** pain or promise in one breath; end-result on screen.
- **3–6 s Reveal:** tool name + what it replaces + verified price angle.
- **6–24 s Three steps:** ~6 s each, one screen region + highlight box per step; step 3 is the escalation ("সবচেয়ে মজার অংশটা").
- **24–27 s Payoff:** result shown full-bleed, one number pill.
- **27–30 s CTA:** ONE action — comment a keyword OR save OR follow.
- Voice: warm human Bangla, short sentences, one continuous take, numbers spoken and shown huge at the same moment. Source voice is Hindi with Roman-script on-screen phrases and English SEO titles [V]; Antuar's equivalent is Bangla voice + Bangla phrases + Bangla title with English tool-name keywords. Source speech pace ≈ 2.8–3.4 words/s [I, one caption file]; Bangla target ≈ 65–80 words total for 30 s.
- Retention devices to keep [V]: open loop in the hook (result shown, method withheld), numbered steps, escalation beat, keyword CTA, progress hairline, phrase swaps as a metronome.

## 8. Audio

- Voiceover on top, one continuous take; music bed low under voice, ducked −4 dB under speech [U for source music choice — not analysed].
- Measured source loudness: −12.1 to −13.7 LUFS integrated, true peak ≈ −2 dBTP [V]. Antuar target: ≈ −14 LUFS, true peak ≤ −1 dBTP.
- Micro-SFX [I/U]: pop on pill/icon entrances, soft whoosh on reframes, click on cursor taps, tick on checklist rows. Never louder than voice. (SFX presence in source is inferred from edit style, not verified.)

## 9. Packaging: title, thumbnail, description

- Title formula [V]: English search phrase first, tool names named, a number or `Free`/`Unlimited` claim, `#shorts` last. Antuar version: Bangla promise + English tool name + one verified number, e.g. structure `〈Bangla hook〉 | 〈Tool〉 দিয়ে 〈কাজ〉`. Never an unverified `unlimited/free` claim — state the real limit instead.
- Thumbnail [I/U]: no separate custom thumbnail verified; the first frame (hook headline + end-result screen) does the job. Design frame 1 as the poster: biggest keyword, clearest result, nothing mid-animation.
- Description [V]: 2–4 short paragraphs restating the steps, the actual prompts/links so viewers save the video, then a keyword line and hashtags. This save-worthy description is part of the style — keep it.

## 10. Render specification

- 1080 × 1920, 30 fps, H.264, CRF 17–19 (or ≥ 12 Mbps), AAC 192 kbps.
- Screen recordings captured at ≥ 1080 wide, cropped — never upscaled blurry; all added text rendered as sharp vector layers.
- Export frame 1 (hook at its most complete) as the poster/thumbnail.
- File name: `YYYY-MM-DD-topic-slug.mp4`.

## 11. Quality gate (check before delivering)

- [ ] Frame 1 already shows hook headline + end result; no intro/logo.
- [ ] Headline phrase swaps with the voice; no phrase sits > 2.5 s.
- [ ] Every claim is shown on screen (recording/output) or deleted.
- [ ] Highlight box sits on the exact UI element being named, each step.
- [ ] One accent colour for "good/look here", one warm colour for pain.
- [ ] Progress hairline visible and filling; dead zone stays empty.
- [ ] Something changes every ≤ 3 s; zero linear/frozen motion.
- [ ] Screenshot text legible at phone size; crop tighter if not.
- [ ] ≤ 30 s, one continuous Bangla voice take, single CTA.
- [ ] No copied words, mascot, footage or claims from the source channel.
- [ ] `Free/unlimited/100-per-day` type claims verified with real limits.
- [ ] Description carries the prompt/link promised in the CTA.

## 12. Master prompt (paste this to an AI video/coding agent)

```text
Create a faceless screen-proof tool-tutorial Short, 1080x1920, 30fps,
max 30 seconds, in the "ar-c" style:

LAYOUT: black background (Antuar option: white) with a soft radial glow at
top-centre. Top: ONE kinetic headline phrase of 1-4 huge bold words that
swaps in sync with the voice every 0.7-2.5s — neutral words white (or
near-black on white), the keyword in lime green #C6FF3D (Antuar: green
#1FA866), pain/paid words in red (Antuar: orange #F5821F). Centre
(y 340-1250): the proof screen — a real screen recording / mocked tool
dashboard / before-after output, rounded corners, slowly pushing in,
with a lime/green highlight box drawn around the exact UI element being
named and a cursor that glides and clicks. Under it a small lime/green
status pill with the step's result (count / FREE / READY). Lower third
stays empty black/white. A 3px lime/green progress hairline at y~1790
fills across the whole video. No bottom captions — the headline is the
caption.

ANIMATION: smooth non-robotic motion only, ease-out with slight overshoot
(cubic-bezier(0.22,1.2,0.36,1)), never linear, never frozen. Headline
phrases slide-up + fade + scale-settle. Highlight box stroke-draws in
300ms. Icons pop staggered. Stamps slam in. Checklist rows tick one by
one. Numbered steps get a 1s chapter card: giant 01/02/03 + one-word
label. Confetti burst only on payoff and CTA. New visual every 1.5-3s.

SCRIPT: 0-3s pain/promise hook with end result already on screen.
3-6s reveal tool name + what it replaces + verified price angle.
6-24s three numbered steps shown on screen, step 3 = escalation.
24-27s payoff result full-bleed with one number pill. 27-30s ONE CTA:
comment one keyword (typed on screen in a mock comment box) or save or
follow. Voice: warm human Bangla, one continuous take, numbers spoken
and shown huge together. Verify every free/unlimited claim before use.

Topic: <WRITE TOPIC HERE>
Tool: <WRITE TOOL NAME HERE>
Hook line: <WRITE HOOK HERE>
Step 1 / 2 / 3: <WRITE STEPS HERE>
CTA keyword: <WRITE KEYWORD HERE>
```

## 13. Scene plan format (fill one row per scene before rendering)

```json
{ "scene": 1, "step": "hook", "time": "0.0-3.0s", "skin": "white", "headline_phrases": ["এই কাজটা", "এখন {এক ক্লিকে}", "হয়ে যায়"], "proof_screen": "screen recording: tool output playing, full width", "highlight_target": "Generate button, lower centre of proof screen", "status_pill": "READY", "voice_line": "এই কাজটা এখন এক ক্লিকে হয়ে যায়।", "motion_notes": "phrase swaps on voice, slow push-in, highlight box draws in"
}
```

Rules: `{word}` = keyword colour; headline phrases must cover the voice
line exactly, 1–4 words each; every scene names its proof-screen type
from section 5 and its highlight target; durations sum to ≤ 30 s.

## 14. What NOT to do

- No face cam, no talking head, no stock lifestyle footage.
- No bottom caption track competing with the kinetic headline.
- No claim without on-screen proof; no unverified `free/unlimited` claims, no fake scores/results presented as real (label samples as samples).
- No DM/link promise in the CTA unless it will actually be delivered.
- No tiny screenshot text: crop tighter or cut the step.
- No linear easing, frozen frames, wipes, fade-to-black, logo intros.
- No copying the source channel's phrases, mascot, footage, or layout proportions exactly — same style system, original words and recordings.
- No second CTA, no second accent colour, no clutter in the dead zone.
