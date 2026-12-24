# ar-d v2: "প্রমাণ কার্ড" ভিডিও স্টাইল

## সহজ কথায়
সাদা ডট-গ্রিড পর্দা, উপরে ছোট বড় শিরোনাম, মাঝখানে একটাই কার্ড। কার্ডের ভেতরে অ্যানিমেটেড ডায়াগ্রাম কথাটা বুঝিয়ে দেয়। রং পিংক, নীল, হলুদ। দেখতে পরিষ্কার, ভেতরে সমৃদ্ধ।

## 1. Fixed rules
- 1080 × 1920, 30 fps, max 30 s, faceless.
- One topic per video, one idea per scene, one CTA.
- Bangla voiceover in one continuous take, 60–75 words. Technical terms stay in English.
- Show, don't tell: every voice line has a matching visual action.

## 2. Colours and type
| Name | Hex | Use |
|---|---|---|
| White | #FFFFFF | Background, card |
| Ink | #14182B | Main text |
| Blue | #2456E6 | Steps, lines, nodes, main chips |
| Pink | #E8437F | Problem, warning, key connection |
| Yellow | #FFD43B | One headline highlight |

Tints: blue #DFE6FB, pink #FDE8F0, yellow #FFF1BD (decoration and soft chips only).
Font: Hind Siliguri. Headline 118 px Bold, card text 60–76 px, smallest 40 px.

## 3. Layout (px)
| Element | Position |
|---|---|
| Step pill (ধাপ ১ / ৪) | y 100, centred, step scenes only |
| Headline, 2–3 words | y 230, side margins 64 |
| Proof card | x 64, y 560, 952 × 800, radius 40 |
| Scene dots (1 per scene) | y 1440, done = pink |
| Empty safe zone | y 1500–1920 |

Background: dot grid every 54 px at 12% blue. Two soft circles at the screen edges (pink, yellow), drifting slowly, never behind text.

## 4. Signature
1. The card stays for the whole video; only its content changes.
2. A blue border draws clockwise around the card and closes exactly at the end.
3. Card change = horizontal squeeze-open, 350 ms.

## 5. Visual library (one per scene)
| Visual | Animation | Best for |
|---|---|---|
| Chat bubble | pops, then big pink ? | Hook |
| Fill the blank | options pop one by one | Prediction, quiz |
| Split into chips | sentence, arrow, chips, numbers | Breaking into parts |
| Weighted arcs | lines draw; thicker = stronger | Relationships |
| Layer network | links draw, nodes light in waves | Inner processing |
| Counting bars | bars grow, % counts up | Probability, comparison |
| Build loop | words add one by one, then ↻ | Repeating process |
| Warning card | pink !, then save bubble | Ending |

## 6. Motion
- Easing: cubic-bezier(0.22, 1.2, 0.36, 1). Nothing linear except the border.
- Items enter in order: pop from 70% size, 250–600 ms apart, following the voice.
- Headline rises 30 px and fades in, 250 ms.
- All items land at least 0.5 s before the scene ends.
- Something is always moving, but only one thing asks for attention.

## 7. 30-second timeline
| Time | Part | Headline | Visual |
|---|---|---|---|
| 0–3 | Hook | question | Chat bubble |
| 3–6 | Core answer | short answer | Fill the blank |
| 6–11 | Step 1 | what happens first | Split into chips |
| 11–16 | Step 2 | what connects | Weighted arcs |
| 16–20 | Step 3 | what processes | Layer network |
| 20–24 | Step 4 | how it decides | Counting bars |
| 24–27 | Repeat | the cycle | Build loop |
| 27–30 | Limit + CTA | যাচাই করো | Warning card |

For non-technical topics, keep the timing and pick other visuals from section 5.

## 8. Audio
Soft music under the voice (ducked), a small pop on chips, a tick on counters. About -14 LUFS, true peak -1 dBTP.

## 9. Quality check
- [ ] Hook is visible on the first frame.
- [ ] Nothing overlaps or leaves the card; Bangla letters render correctly.
- [ ] Headline is readable in under 1 second.
- [ ] Facts verified; made-up numbers marked "উদাহরণ".
- [ ] Limit is stated; one CTA; 30 s or less.

## 10. Master prompt
```text
Make a faceless animated explainer (1080x1920, 30fps, max 30s) that follows
the ar-d v2 "Proof Card" style in this file exactly.
Topic: <topic>
Audience: <who>
Hook question: <hook>
4 steps: <steps>
Limit to mention: <limit>
CTA: <save / follow / comment>
First give a scene table (time, headline, visual, voice line).
After my approval, render it.
```
