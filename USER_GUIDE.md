# AR-ISO User Guide

## 1. Interactive 3D Product Studio (Three.js + GSAP)
Run:
```powershell
python C:\ar-iso\backend\server.py
```
Open http://127.0.0.1:8787/ in Chrome:
- Edit Brand Name, Product Name, and Tagline to update both the **3D embossed label** and the **animated end card**.
- Switch between **Perfume Bottle**, **Skincare Jar**, **Beverage Bottle**, **Electronics Slab**, or **2.5D Product Image Stage**.
- Upload your own product image (`PNG/JPG`) or a **Spline `.glb` export** (watermark-free!).
- Pick any of the **9 visual presets** and duration (**15s / 30s / 60s**).
- Scrub the GSAP timeline, pause/play, or click **Save Frame PNG**.

## 2. Automated Commercial Export (MP4)
```powershell
python C:\ar-iso\core\studio_pipeline.py `
  --project-id "brand_ad_001" `
  --product "Noir Aurum" `
  --brand "MAISON AURELIA" `
  --style "luxury_cinematic" `
  --duration 15 `
  --aspect "16:9" `
  --render-preview --render-final
```
Supported aspect ratios: `16:9` (1920x1080), `9:16` (1080x1920), `1:1` (1080x1080).
Outputs are saved to `C:/ar-iso/projects/<id>/`, `C:/ar-iso/exports/`, and `C:/ar-iso/cloud/drive_mirror/final_ads/` with automated `quality_report.md`.

## 3. Command Dashboard
Open http://127.0.0.1:8787/dashboard.html to view live CPU/RAM/disk health, software status, active projects, render queue, latest video preview, error log, and repair history.
