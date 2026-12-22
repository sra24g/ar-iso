# Workflow: Google Colab Free GPU Processing

1. Sync `cloud/drive_mirror/` contents to `MyDrive/ar-isp/` in Google Drive.
2. Open `C:/ar-isp/colab/ar_isp_free_gpu.ipynb` in Google Colab (`https://colab.research.google.com/`).
3. Select a GPU runtime if available (notebook handles any GPU or CPU fallback).
4. Manually authorize Google Drive mounting (do not automate login/OAuth consent).
5. Run GPU/VRAM/CUDA probe and micro-benchmark cell before choosing workloads.
6. Run chunked render/enhancement jobs; checkpoints save to `MyDrive/ar-isp/checkpoints/`.
7. On disconnect, re-open, re-mount Drive, and re-run Resume cell.
8. Download verified outputs to `C:/ar-isp/exports/` or `C:/ar-isp/cloud/drive_mirror/final_ads/`.
