# AR-ISO System Architecture

```text
PRODUCT INPUT (Image + Brand + Product + Style + Duration + Aspect Ratio)
        │
        ▼
┌──────────────────────┐
│ core/product_analyzer│  Pillow/NumPy palette, framing & ratio (no invented specs)
└──────────┬───────────┘
           ▼
┌────────────────────────┐
│ core/creative_director │  Concept, VO cues, 9 visual presets, storyboard JSON/MD
└──────────┬─────────────┘
           ▼
┌────────────────────────────────────┬─────────────────────────────────────┐
│   LOCAL LIGHTWEIGHT TIER           │    CLOUD TIER (Google Colab GPU)    │
│ • frontend/ (Three.js + GSAP)      │ • colab/ar_iso_free_gpu.ipynb       │
│ • Eco WebGL preview (HD 5500 safe) │ • Dynamic GPU/VRAM/CUDA probe       │
│ • core/perfume_ad_renderer.py      │ • Real-ESRGAN / SDXL / TripoSR GLB  │
│ • FFmpeg 9.0.2 assembly + audio    │ • Chunked jobs + checkpoints        │
│ • Optional Remotion (<=3 team)     │ • Manual Drive auth (MyDrive/ar-iso)│
└──────────┬─────────────────────────┴─────────────────────────────────────┘
           ▼
┌──────────────────────┐
│ core/qa_verifier.py  │  FFprobe streams, blackdetect, volumedetect, full decode
└──────────┬───────────┘
           ▼
exports/<project>_final_ad.mp4  +  cloud/drive_mirror/final_ads/  +  Dashboard
```

## Existing Computer Automation Layer
Uses the pre-installed **CS Computer Skill** (`C:/Users/antua/.gemini/config/plugins/cs/skills/cs/SKILL.md`) for verified desktop/GUI operations. No duplicate computer-use software is installed.
