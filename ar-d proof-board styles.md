# ar-d Proof Board: ১০ সেকেন্ডের ডেটা ভিডিও

## সহজ বাংলায়
সাদাটে গ্রিড পটভূমি, উপরে বড় বাংলা হেডলাইন, মাঝখানে সাদা বোর্ডে দুইটা বার, আর একটা ফোকাস ফ্রেম যেটা কথার বিষয়ের উপর সরে যায়। মুখ নেই, ভয়েস ছাড়াও বোঝা যায়।

## Canvas
- 1080 × 1920, 30 fps, 10 s, H.264 (CRF 18), AAC 192 kbps.

## Colour
| Use | Value |
|---|---|
| Background | `#FAF8F3` |
| Grid | `#14161F` at 5%, 48 px cells, 2 px lines |
| Text | `#14161F` |
| Tag, progress line, "now" bar | `#1D6FE0` |
| Old bar | `#C9CCD6` |
| Focus frame, question highlight | `#F5821F` |
| Result highlight and frame | `#1FA866` |

Text on orange or green is dark, never white.

## Type
Hind Siliguri Bold. Headline 118 px (line height 1.35), numbers 72 px, board text 48 px, note 46 px, tag 40 px, sample label 36 px.

## Layout (px)
| Element | Position |
|---|---|
| Progress line, 8 px | x 64–1016, y 96 |
| Topic tag | x 64, y 156 |
| Headline, centred, 2 lines | y 240 |
| Board, radius 32, soft shadow | x 64–940, y 600–1320 |
| Bars, 220 px wide, radius 18 on top | x 214 and 570; 100 = 380 px tall |
| Note | y 1350 |
| Below y 1420 | empty |

## Motion
- Headline: rises 40 px with overshoot (0.35 s), fades out in 0.14 s, then grows 1.00 → 1.025.
- Old bar rises 0–0.9 s. New bar starts small, then grows from 3.2 s while its number counts 100 → 106.
- Board floats ±6 px.
- Focus frame: 8 px border, radius 26, slight pulse. Travels in 0.45 s with overshoot. Turns green at 6.8 s.
- Note slides up 40 px at 7.6 s.
- No linear entrances. The progress line is the one linear element.

## Timeline
| Time | Headline ({} = highlight) | Board and frame |
|---|---|---|
| 0–3 s | অর্থনীতি {বড় হওয়া} মানে? | Old bar 100, "?"; frame around the chart |
| 3–6.8 s | বেশি {পণ্য} আর সেবা | New bar grows to 106; frame on this year |
| 6.8–10 s | {৬%} প্রবৃদ্ধি | Frame on the gap; income note |

## Sound
Soft synth chords every 2 s, short tones at 0, 3, 6.8, 7 and 7.6 s, fade out in the last 0.5 s. No voiceover.

## Rules
- One idea and one focus target at a time.
- Label invented numbers "উদাহরণ".
- State the limit of the claim on screen.

## Reuse prompt
```text
Make a 10s faceless 1080x1920 30fps video in the style described in this file.
Topic: <TOPIC>. Question (0-3s): <QUESTION>. Explanation (3-6.8s): <POINT>.
Result (6.8-10s): <NUMBER + LABEL>. Limit note: <NOTE>.
Data: <OLD VALUE, NEW VALUE, SOURCE or "উদাহরণ">.
```
