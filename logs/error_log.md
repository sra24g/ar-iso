# AR-ISP Error Log

## Render Run 2026-12-22 (`perfume_luxury_001_preview`)
- **Symptom:** Preview render stalled at 100% CPU with `preview.mp4` at 0 KB after 180s.
- **Root Causes Identified:**
  1. `subprocess.Popen(..., stdin=PIPE, stderr=PIPE)` deadlock on Windows when FFmpeg writes progress to `stderr` while Python feeds raw frames to `stdin`.
  2. Per-frame full-canvas `ImageFilter.GaussianBlur` overloaded Intel Core i3-5005U (2C/4T).

## Render Run 2026-12-22 (`demo_saas_ui` audio synthesis)
- **Symptom:** NumPy `RuntimeWarning: overflow encountered in exp` in `generate_style_audio()`.
- **Root Cause:** `np.exp(-dt_t * 25.0)` evaluated on negative `dt_t` values before masking, producing `inf`/`NaN` in float32 audio buffer.

## Visual QC 2026-12-22 (`vector-documentary` & `bangla-explainer` SVG arms)
- **Symptom:** Extracted frame `f0028.jpg` showed detached, clipped waving arm on both SVG characters.
- **Root Cause:** CSS `transform-origin` on SVG `<g>` evaluated in CSS box space instead of SVG user coordinates, and SVG `viewBox` clipped rotated hand.
