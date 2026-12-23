# Bangla Typography & Shaping Reference

- **Bundled Fonts (`assets/fonts/` relative to project root):**
  - `HindSiliguri-Regular.ttf` (400)
  - `HindSiliguri-SemiBold.ttf` (600)
  - `HindSiliguri-Bold.ttf` (700)
  - `NotoSansBengali.ttf` (Variable weight 100–900)
  - System fallback: `Nirmala UI`
- **Why Chromium/HyperFrames:** Python Pillow on Windows without `libraqm`/`HarfBuzz` cannot shape Bengali conjuncts (`যুক্তবর্ণ`) accurately. Chromium uses HarfBuzz natively and shapes Bengali conjuncts (`প্রযুক্তি`, `স্বয়ংক্রিয়`, `শিক্ষামূলক`, `টাইমস্ট্যাম্প`, `যুক্তবর্ণ`) cleanly.
- **Word-Level Subtitles:** Use `colab/ar_isp_motion_graphics.ipynb` (`faster-whisper` on Colab GPU with `language='bn'`) to produce `<name>.words.json`, then pass `--transcript <file.words.json>` to `core/motion_pipeline.py` for real-time current-word highlighting and audio-driven scene timing.
- **Safe Subtitle Positioning:**
  - `16:9` (`1920x1080`): `left/right >= 8%`, `bottom >= 32px`.
  - `9:16` (`1080x1920`): `bottom >= 22%` (clears Shorts/Reels/TikTok captions & buttons), `right >= 15%` (clears icon rail).
