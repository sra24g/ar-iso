# AR-ISP Motion Design Quality Rules
*(Adapted from `haidrrrry/claude-remotion-skill` MIT + HyperFrames motion standards)*

1. **No Linear Easing:** Every tween uses expressive physics (`back.out(1.4)`, `power3.out`, `expo.out`, `sine.inOut`) or Remotion `spring()`.
2. **Multi-Property Entrances:** Never animate bare opacity alone — pair `opacity` + `translateY/X` + `scale` (`0.92–0.95 -> 1.0`).
3. **Stagger Everything:** Offset cards, bars, headlines, and terminal lines by `0.09–0.18s` (3–6 frames at 30fps).
4. **Faster Exits:** Exit scenes cleanly in `0.30–0.40s` so cuts stay crisp and energetic.
5. **Subtle Micro-Motion:** Cards and badges resting >2s include gentle floating/scale breathing.
6. **Five-Layer Depth Stack:**
   1. Gradient / textured background grid
   2. Soft atmospheric glow / dots
   3. Hero vector graphics, UI cards, typography
   4. Color & contrast framing (scrims for >= 4.5:1)
   5. Subtle edge vignette
7. **Deterministic Contract:**
   - Root declares `data-composition-id` and `data-duration`.
   - Timed scenes use `class="clip"`, `data-start`, `data-duration`.
   - Single paused GSAP timeline registered at `window.__timelines[id]`.
   - Zero `repeat: -1`, zero unseeded `Math.random()`, zero `Date.now()`.
8. **Mandatory Render-Inspect Loop:** Extract QC frames at ~12%, 45%, and 80% duration, visually inspect text clipping, Bengali conjunct shaping, overlap, and safe margins before final delivery.
