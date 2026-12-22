# AR-ISP Repair History

## Repair #1 — 2026-12-22 (`core/perfume_ad_renderer.py`)
- **Issue:** Windows FFmpeg `stdin`/`stderr` pipe deadlock + excessive per-frame GaussianBlur CPU load.
- **Fix Applied (Attempt 1 of 3):**
  1. Redirected FFmpeg `stderr` to a temporary `.ffmpeg.log` file (`-hide_banner -loglevel warning`).
  2. Precomputed soft blurred gold sweep & pedestal glow sprites **once** before the frame loop and switched per-frame transform to `BILINEAR` + `veryfast` preset.
- **Status:** **VERIFIED PASS** — `preview.mp4` (0.659 MB) + `final_ad.mp4` (1920x1080 @ 24 FPS, 15.0s, 2.044 MB, audio peak -5.3 dB, 0 black frames, clean decode) completed in 113.5s.

## Repair #2 — 2026-12-22 (`engines/hyperframes/render_html_video.py`)
- **Issue:** Negative `dt_t` caused `np.exp(-dt_t * 25.0)` overflow in `generate_style_audio()`.
- **Fix Applied:** Clamped `pos_dt = np.maximum(dt_t, 0.0)` before calling `np.exp()`.

## Repair #3 — 2026-12-22 (`vector-documentary` & `bangla-explainer`)
- **Issue:** Detached/clipped waving SVG arm in Scene 1.
- **Fix Applied:** Replaced CSS `transform-origin` with GSAP `svgOrigin` anchored directly at shoulder coordinate, set `overflow: visible`, widened `viewBox`, and brightened narrator hair contrast (`#3b2c25`).
- **Status:** **VERIFIED PASS** — Re-rendered `demo_vector_doc.mp4` (`1.147 MB`) & `demo_bangla_explainer.mp4` (`0.853 MB`); both `f0028.jpg` frames confirmed arms firmly anchored at shoulders and zero clipping.
