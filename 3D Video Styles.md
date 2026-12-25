# style.md: Toon-3D Vertical Explainer

## 0. Role, goal and inputs
**Role:** You are a motion designer and 3D explainer director.
**Goal:** Make any new topic in this exact visual style. This file defines the STYLE only. Never copy the reference video's subject (motor, magnets, battery, fan) unless the topic needs it.
**Problem this solves:** New videos must look like one series, not like separate productions.
**Inputs:** `TOPIC` (required), `AUDIENCE` (default: SSC students, assumed), `LANGUAGE` (default: Bangla with common English terms), `DURATION` (default 45–70 s), script or voiceover (optional).

Tags: **[M]** measured or seen in the reference. **[A]** assumption, change if needed.

## 1. Canvas
- 9:16, 30 fps [M]. Export 1080×1920 [A]; the reference is 720×1280 [M]. All px values below are for 1080×1920.
- H.264 MP4, loudness -14 LUFS integrated [M].

## 2. Art direction
- Toon-shaded (cel-shaded) 3D that reads like a clean children's science toy set [M].
- Every object has a dark outline, 4–5 px, color `#291E31`.
- Flat colors, 2 tones per material (base + one shade). Hard-edged cast shadows. No gloss, no photo textures.
- Chunky, rounded, simplified shapes. Parts are oversized so they read on a phone.
- Human presence = hands only (warm brown, `#DC8C54`), entering from the frame edge to build, press, hold or flip things. No faces, no presenter.
- Mild perspective, camera at table height or slightly above.

## 3. Color tokens (approximate, sampled from compressed video)
| Token | Hex | Use |
|---|---|---|
| ink | `#291E31` | outlines, pill text, dark parts |
| white | `#FCFCFA` | captions, labels, pills |
| yellow | `#FCD11C` | keyword highlight, step number, positive/hero part |
| orange | `#FF7324` | main working part |
| red | `#FC343C` | pole or side A, warnings |
| blue | `#2F6FF0` | pole or side B |
| green | `#1FB866` | real-world example object |
| wall | `#D5F3EE` | day background |
| floor | `#FFF8BF` | table surface |
| night | `#2B266A` | problem-state sky |

Color meaning stays fixed for the whole video. One concept = one color.

## 4. Environment
- **Day (default):** mint wall, cream table, a soft-blurred window with pale city buildings and clouds, a plant silhouette at the edge.
- **Night (problem state):** the same room with navy sky, moon, stars, lit city windows, whole scene darkened about 25–30%.
- **Focus mode:** for close-ups, plain mint wall with no window.
- Background is always low contrast and slightly blurred. The subject is sharp.

## 5. Layout zones (1080×1920)
| Zone | y position | Content |
|---|---|---|
| Top safe | 0–220 | empty |
| Step pill | center 293 | current step |
| Stage | 420–1420 | subject, centered, 70–95% of width |
| Caption | center 1520 | one line |
| Bottom safe | 1620–1920 | table only (platform UI covers it) |

A large close-up may run behind the caption; the caption stays readable because of its outline.

## 6. Typography
- Font: Hind Siliguri Bold or Anek Bangla ExtraBold [A, visual match]. English words use a matching bold sans.
- **Caption:** 68–72 px, white, ink outline 8 px, centered, max width 960 px, ONE line, 2–5 words. Highlight 1–2 key words (usually the last) in yellow.
- Too long for one line: split into two captions. Never shrink below 56 px.
- **Step pill:** white capsule, height 111 px, 7 px ink border, fully rounded, centered. Left: yellow circle (78 px, ink border) with the step number. Right: 3–5 word instruction, 51 px, ink. Width fits content.
- Repeated action: add a red counter in the pill (×2, ×3, ×5).
- **Callout:** white rounded box (radius 16 px, 5 px ink border), 45 px ink text, 1–2 words, joined to the part by a thin leader line ending in a small ring. Max 2 on screen.

## 7. Diagram overlays
- **Flow:** small white triangles with ink outline move continuously along a path (current, water, data, money), about 90 px apart [A].
- **Direction:** large white curved arrow with ink outline above the moving object.
- **Identity badges:** colored circles (80–100 px) with a white letter, sign or number, attached to parts and moving with them.
- **Highlight:** yellow ring around the exact problem spot.
- **Action spark:** short yellow radiating lines where a finger touches or something connects.
- **Emotion:** small icons that pulse (e.g. pink hearts when two things "won't let go"). Max 1 type per scene.

## 8. Motion
- **One continuous world. No hard cuts [M].** Objects move, assemble, swap or transform into the next state.
- Caption entrance: scale 70% → 100% in 0.10–0.17 s. No exit animation.
- Caption changes every 1.3–3 s, synced to speech.
- Step pill: stays for the whole step, swaps quickly at the next step.
- Camera: slow push-in to the important part, pull back for the full setup. Each move 0.5–0.8 s, ease in-out [A].
- Something visibly moves at all times. No frozen frame longer than 0.5 s.
- Cause before effect: show the action (hand press), then the result within 0.3 s.
- **Signature transition:** flat objects from the scene (paper sheets, cards) fly toward the camera and cover the frame for about 0.3–0.6 s while the scene changes. Use 1–2 times only.
- **Link transition:** the previous setup fades to a pale ghost behind while the new object slides in, to show "the same thing is inside this".

## 9. Story structure
| Part | Time | What happens |
|---|---|---|
| Hook | 0–2 s | relatable problem, night or tense state, 2–3 word exclamation |
| Goal | 2–4 s | "Shall we build it?" style question |
| Steps | 4–55 s | 3–6 numbered steps |
| Real world | 55–60 s | the same principle inside an everyday object, shown cut open |
| End | 60–65 s | a "what if?" question, no answer given |

Each step: **do → see result → it fails or raises a question → next step fixes it.** Name the technical term only AFTER the viewer has seen it work.

## 10. Voice and sound
- Captions are casual, first person, spoken Bangla with short English terms (battery, ring, current).
- Music bed under the voice, soft clicks, pops and whooshes synced to actions [A, audio content was not reviewed].

## 11. Production steps
1. Break TOPIC into a hook, 3–6 steps, one real-world example and one ending question.
2. Write a table: time, step pill, caption, highlighted words, stage action, camera, overlays.
3. Check the facts and the cause-and-effect of every step.
4. Assign color tokens to concepts.
5. Build the reusable set (room, table, window, hands), then topic models.
6. Animate, add overlays, then captions.
7. Review with section 13, then export.

For abstract topics (math, history, economics), turn ideas into physical toy objects on the same table: blocks, coins, scales, pipes, cards, maps.

## 12. Avoid
Hard cuts; photorealism; gradient-heavy or neon design; more than one caption line; paragraphs on screen; text over badges or key parts; presenter or cartoon faces; new fonts or colors per video; decorative objects that compete with the subject; logos or watermarks unless supplied.

## 13. Review checklist
- [ ] 1080×1920, 30 fps, 45–70 s
- [ ] Problem is clear within 2 s, sound off
- [ ] Every caption is one line, 2–5 words, inside its zone, no broken Bangla conjuncts
- [ ] Every object has the ink outline
- [ ] Each step has a pill with the correct number
- [ ] No hard cuts, no freeze over 0.5 s
- [ ] Color meanings stay consistent
- [ ] Science or facts verified
- [ ] Ends with a question

## 14. Deliverables
For each new topic: (1) the scene table from step 11.2, (2) the final video or animation source, (3) a list of any deviations from this file.
