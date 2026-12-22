# AR-ISP System Inspection Report (Cloud-First Architecture)

Generated: 2026-12-22
Workspace: `C:/ar-isp/`
Master Skill: `C:/ar-isp/.agents/skills/ar-isp/SKILL.md`
Architecture: **Cloud-First Lightweight WebGL + Programmatic Video (NO Blender, NO local heavy AI)**

## Hardware Summary & Safety Constraints

| Component | Detected Value | Assessment |
| --- | --- | --- |
| Operating System | Microsoft Windows 11 Pro (`10.0.26300`, Build `26300`, 64-bit) | Supported |
| CPU | Intel(R) Core(TM) i3-5005U @ 2.00GHz (2 Cores / 4 Logical Threads) | Suitable for scripting, lightweight previews, FFmpeg assembly. Avoid heavy CPU rendering. |
| RAM | 11.9 GB DDR3 total (~3.8 GB free at inspection) | Protect headroom. Run max 1 preview tab, no local LLM/diffusion weights. |
| Disk (`C:`) | ~118.6 GB total / **~15.59 GB free** | Keep local footprint minimal. Do NOT install Blender, CUDA toolkits, or AI model checkpoints. |
| GPU | Intel(R) HD Graphics 5500 (Driver `20.19.15.5107`, ~1 GB shared VRAM) | Supports WebGL via Chrome/Edge with adaptive low-poly optimization. NO NVIDIA/CUDA locally. |
| Internet | Connected (`threejs.org` HTTP 200) | Ready for CDN/Cloud/Colab workflows |
| Execution Privileges | Standard User (`IsAdmin: False`) | User-scope operations only; UAC/admin approval required for system-wide installers |

## Existing Software & Dependency Inventory

| Tool | Status | Version / Path | Notes |
| --- | --- | --- | --- |
| Google Chrome | Installed | `159.0.8154.112` (`C:\Program Files\Google\Chrome\Application\chrome.exe`) | Primary WebGL / Spline / Colab browser |
| Microsoft Edge | Installed | `157.0.4341.60` | Fallback browser |
| Python | Installed | `3.15.1` (`C:\Users\antua\AppData\Local\Programs\Python\Python315\python.exe`) | Already includes `numpy`, `pillow`, `opencv-python-headless`, `fastapi`, `uvicorn`, `requests`, `srt` |
| Node.js | Installed | `v26.13.0` (`C:\Program Files\nodejs\node.exe`) | Ready for Three.js / GSAP / Remotion |
| Git | Installed | `2.56.0.windows.4` (WinGet MinGit) | Ready |
| FFmpeg / FFprobe | Installed | `9.0.2-full_build` (Gyan.FFmpeg via WinGet) | Primary local video assembly & QA engine |
| CS Computer Skill | Installed | `C:\Users\antua\.gemini\config\plugins\cs\skills\cs\SKILL.md` | Reused directly (NO duplicate computer-use tool installed) |
| Blender | Intentionally NOT Installed | Prohibited by hardware-protection policy | Cloud-first Three.js + Spline + Colab pipeline used instead |
| Google Drive Desktop | Not Installed | Optional — prefer browser-based Colab Drive mounting | Avoid extra background RAM/disk footprint |

## Local vs Cloud Workload Split

- **Safe Locally:** Product image analysis (Pillow/OpenCV), creative scripts & storyboards, lightweight Three.js WebGL previews (720p cap, low-poly, adaptive pixel ratio), GSAP timeline motion, FFmpeg audio/video assembly & QA, local dashboard server.
- **Offload to Google Colab Free GPU:** Optional AI background generation, image enhancement (Real-ESRGAN), image-to-3D reconstruction, heavy Python video/image processing.
- **Browser-Based (Manual Account):** Spline editor (free tier has watermark & 2-variable limit; GLB export usable inside Three.js).
