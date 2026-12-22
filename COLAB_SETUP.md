# Google Colab Free GPU Setup Guide

## Steps (Manual Authentication Required)

1. Visit https://colab.research.google.com/ and sign in with your Google account.
2. Click **File → Upload notebook** and upload `C:/ar-isp/colab/ar_isp_free_gpu.ipynb`.
3. Click **Runtime → Change runtime type** and select a GPU accelerator if available (Colab Free does not guarantee a T4/L4/A100).
4. Run **Cell 1** to mount Google Drive manually. Review Google's OAuth prompt yourself and approve access. Cell 1 automatically creates:
   - `MyDrive/ar-isp/incoming_products/`
   - `MyDrive/ar-isp/projects/`
   - `MyDrive/ar-isp/render_jobs/`
   - `MyDrive/ar-isp/rendered_scenes/`
   - `MyDrive/ar-isp/final_ads/`
   - `MyDrive/ar-isp/assets/`
   - `MyDrive/ar-isp/checkpoints/`
   - `MyDrive/ar-isp/backups/`
5. Run **Cell 2** to probe the actual assigned GPU, VRAM, CUDA version, and matrix-multiply benchmark.
6. Upload product assets or pending `render_jobs/*.json` into Drive, then run **Cells 3–6**.

## Honest Limitations

- Browser-based **Spline** and **Three.js WebGL** previews run in your browser — they do not attach directly to Colab's CUDA GPU.
- Use Colab for Python-based AI image enhancement, backdrop generation, GLB reconstruction, and FFmpeg cloud encoding.
- On disconnect, reopen the notebook, re-mount Drive, and re-run **Cell 4** — checkpoints resume safely.
