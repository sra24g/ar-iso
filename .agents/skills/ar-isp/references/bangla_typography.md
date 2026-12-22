# Bangla Typography & Shaping Reference

- **Bundled Fonts (`C:/ar-isp/assets/fonts/`):**
  - `HindSiliguri-Regular.ttf` (400)
  - `HindSiliguri-SemiBold.ttf` (600)
  - `HindSiliguri-Bold.ttf` (700)
  - `NotoSansBengali.ttf` (Variable weight 100–900)
  - System fallback: `Nirmala UI`
- **Why Chromium/HyperFrames:** Verified on this Windows PC that Python Pillow reports `PIL_raqm: False`, `PIL_harfbuzz: False` — meaning Pillow **cannot** shape Bengali conjuncts (`যুক্তবর্ণ`) accurately. Chromium uses HarfBuzz natively and shapes Bengali conjuncts (`প্রযুক্তি`, `স্বয়ংক্রিয়`, `শিক্ষামূলক`, `টাইমস্ট্যাম্প`, `যুক্তবর্ণ`) cleanly.
- **Word-Level Subtitles:** Use `colab/ar_isp_motion_graphics.ipynb` (`faster-whisper` on Colab GPU with `language='bn'`) to produce `<name>.words.json`.
- **Safe Subtitle Positioning:** Keep bottom strip within `left/right >= 8%`, `bottom >= 24px`, high-contrast dark scrim with yellow (`#f6c945`) active keyword highlight.
