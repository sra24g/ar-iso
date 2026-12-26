# Workflow: Cloud-First Product Advertisement Production

1. Check PC health:
   `python C:/ar-iso/scripts/system_health.py`
2. Run product pipeline (creates brief, script, storyboard, Three.js project config, render job JSON, and optionally renders deterministic MP4):
   `python C:/ar-iso/core/studio_pipeline.py --project-id "my_ad_001" --product "Product Name" --brand "Brand Name" --style "luxury_cinematic" --duration 15 --aspect "16:9"`
3. Preview interactively in Chrome via lightweight Three.js + GSAP studio:
   Open `http://127.0.0.1:8787/studio?project=my_ad_001` (keep max 1 WebGL tab open).
4. Optional cloud AI enhancement/backdrop:
   Upload assets to `MyDrive/ar-iso/incoming_products/` and run `colab/ar_iso_free_gpu.ipynb`.
5. Export final MP4 via Python/FFmpeg compositor (`core/perfume_ad_renderer.py` or `core/video_assembler.py`).
6. Verify MP4 via `core/qa_verifier.py` (`ffprobe`, black frames, audio peaks, full decode).
7. Mirror verified outputs into `C:/ar-iso/cloud/drive_mirror/final_ads/`.
