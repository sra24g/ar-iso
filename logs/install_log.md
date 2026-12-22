# AR-ISP Installation Log

Date: 2026-12-22
Architecture: Cloud-First Lightweight WebGL (NO Blender, NO local AI weights)

| Package / Tool | Action | Source | Result |
| --- | --- | --- | --- |
| Python 3.15.1 | Reused existing | Pre-installed | Verified OK |
| Node.js v26.13.0 | Reused existing | Pre-installed | Verified OK |
| Git 2.56.0.windows.4 | Reused existing | Pre-installed (WinGet) | Verified OK |
| FFmpeg / FFprobe 9.0.2 | Reused existing | Pre-installed (WinGet Gyan.FFmpeg) | Verified OK |
| Google Chrome 159.0.8154.112 | Reused existing | Pre-installed | Verified OK |
| CS Computer Skill 2.2.0 | Reused existing | Installed plugin | Verified OK (`emergency_stop: false`) |
| `pyyaml` 6.0.5 | Installed (`--no-cache-dir`) | PyPI | Verified OK |
| `psutil` 7.2.2 | Installed (`--no-cache-dir`) | PyPI | Verified OK |
| Three.js 0.170.0 + GSAP 3.12.7 | CDN ES module / script | jsDelivr (zero local `node_modules` bloat) | Ready |
| Blender | **NOT Installed** | Prohibited by hardware policy | Skipped |
| Google Drive Desktop | **NOT Installed** | Prefer browser-based Colab mounting | Skipped |
| Local AI Models | **NOT Installed** | Registered for Colab Free GPU only | Skipped |
