# AR-ISO PC Performance Protection Guide

Hardware profile: **Intel Core i3-5005U (2C/4T) · 12 GB DDR3 RAM · Intel HD Graphics 5500 · ~15 GB Free Disk**

## Enforced Safe Defaults

- **No Blender** or heavy desktop 3D software installed.
- **No local AI weights** (ComfyUI / SDXL / TripoSR restricted to Colab GPU).
- **Zero `node_modules` bloat** in the Three.js studio (uses CDN ES modules).
- **Pixel ratio capped at `1.5`** in Eco Mode; auto-reduces to `1.0` if FPS drops below `18`.
- **Particle ceiling:** `80` max (`48` default, auto-throttled to `20` under load).
- **Shadows disabled** in Eco Mode to prevent HD 5500 memory spikes.
- **Streaming video encode:** `perfume_ad_renderer.py` pipes raw frames straight into FFmpeg instead of dumping hundreds of PNGs onto your disk.

## Operator Rules

- Keep at most **1 WebGL browser tab** open while previewing.
- Close heavy background tabs if `system_health.py` reports free RAM `< 1.5 GB`.
- Do not modify registry settings, disable Windows Defender, or run stress tests.
- Archive old exports to Google Drive (`MyDrive/ar-iso/final_ads/`) when free disk drops below `5 GB`.
