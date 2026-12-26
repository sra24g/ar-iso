# AR-ISO v3.0.1 Motion Design Quality Rules
*(Adapted from `haidrrrry/claude-remotion-skill` MIT + HyperFrames motion standards + 6 analyzed YouTube Shorts)*

1. **No Linear Easing:** Every tween uses expressive physics (`back.out(1.4)`, `power3.out`, `expo.out`, `sine.inOut`) or Remotion `spring()`. Linear is reserved only for constant-rate typewriter text progression.
2. **Multi-Property Entrances:** Never animate bare opacity alone — pair `opacity` + `translateY/X` + `scale` (`0.92–0.95 -> 1.0`) or `blur(8px) -> blur(0px)`.
3. **Stagger Everything:** Offset cards, bars, headlines, timeline nodes, and terminal lines by `0.09–0.18s` (3–6 frames at 30fps).
4. **Faster Exits:** Exit scenes cleanly in `0.30–0.42s` so cuts stay crisp and energetic.
5. **Subtle Micro-Motion:** Cards, icons, and badges resting >2s include gentle floating, waveform pulsing, or `100% -> 108%` camera push-in so static frames stay near `0–3%`.
6. **Five-Layer Depth Stack:**
   1. Gradient / dot-grid / textured background
   2. Soft atmospheric orbs / shapes *(low opacity, zero neon glow)*
   3. Hero vector graphics, browser/UI cards, typography
   4. Color & contrast framing (scrims for `>= 4.5:1`)
   5. Subtle edge vignette or diagonal footer dock
7. **Deterministic Contract:**
   - Root declares `data-composition-id` and `data-duration`.
   - Timed scenes use `class="clip"`, `data-start`, `data-duration`.
   - Single paused GSAP timeline registered at `window.__timelines[id]`.
   - Zero `repeat: -1`, zero unseeded `Math.random()`, zero `Date.now()`.
8. **Mandatory Render-Inspect Loop:** Extract QC frames at ~12%, 45%, and 80% duration, visually inspect text clipping, Bengali conjunct shaping, overlap, and safe margins before final delivery.
9. **Continuous-Canvas Continuity (v3.0.1):** For short-form UI explainers, prefer keeping one persistent canvas and swapping cards via `slide`, `blur_fade`, or `focus_pop` rather than jarring full-screen hard cuts.
10. **Focus-Blur Kinetic Bangla Text (v3.0.1):** When narration drives the hero text (`soft_glass_explainer` / `keynote_ice_white`), animate words cleanly from `blur(8px)` + `opacity: 0.12` -> sharp `blur(0px)` + `opacity: 1` using `kineticBlurWords()` (always word-level to preserve Bengali conjuncts).
11. **Hard-Offset Neo-Brutalist Shadows (v3.0.1):** On warm cream dot-grid decks (`cream_neobrutalist`), replace soft fuzzy glows with crisp `2.5–3px` solid dark ink borders and hard offset shadows (`5px 5px 0 #1f1a16`).
12. **Persistent Micro-Chrome HUD (v3.0.1):** Anchor viewer orientation with `createProgressHUD()` — either top-left kicker + top-right segmented progress pills (`dark_editorial_listicle`) or `1/N` counter pill + topic badge (`deep_navy_browser` / `cream_neobrutalist`).
13. **Micro-SFX Sync Grammar (v3.0.1):** Pair UI motion beats with soft synthesized SFX (`pop` for card/bubble, `tick` for typewriter, `slash` for red-`×` stamp, `chime` for checkmark/success, `whoosh_soft`/`slide`/`blur_fade` for scene transitions). Mix to `-14 LUFS` with tight VO dynamics (`LRA 2.4–4.8 LU`).
14. **Numeral & Honesty Discipline (v3.0.1):** Use Bangla digits (`০–৯`) consistently inside Bangla copy via `toBanglaDigits()`, keeping Latin digits for version labels (`5.6`, `3.1`). Label sample prices or simulated outputs (`EXAMPLE` or micro-disclaimer footer).
15. **Loopable Recap End Card & CTA (v3.0.1):** End listicles with either a clean static summary thumbnail frame (~2s), an unblurred icon recap grid, or a simulated `Comment: KEYWORD` + `Post`/`Follow` interactive CTA card.
