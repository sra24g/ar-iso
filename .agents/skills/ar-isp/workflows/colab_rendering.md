# Workflow: Google Colab Free GPU Preprocessing

1. Sync `cloud/drive_mirror/` contents to `MyDrive/ar-isp/` in Google Drive.
2. Upload `colab/ar_isp_motion_graphics.ipynb` to Google Colab (`https://colab.research.google.com/`).
3. Select a GPU runtime if available (notebook detects actual GPU/VRAM dynamically).
4. Manually authorize Google Drive mounting (do not automate login/OAuth consent).
5. Run `faster-whisper` cells for Bangla (`bn`) or English (`en`) word-level timestamp JSON (`*.words.json`).
6. Download `*.words.json` locally and pass `--transcript` to `core/motion_pipeline.py`.
