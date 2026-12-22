"""AR-ISP v2.0 2D Motion Graphics System Health Check."""
from __future__ import annotations

import json
import platform
import shutil
import sys
from pathlib import Path

import psutil

ROOT = Path("C:/ar-isp")


def check_health() -> dict:
    vm = psutil.virtual_memory()
    disk = shutil.disk_usage("C:/")
    cpu_pct = psutil.cpu_percent(interval=0.2)
    ram_free_gb = round(vm.available / (1024 ** 3), 2)
    disk_free_gb = round(disk.free / (1024 ** 3), 2)

    warnings = []
    if ram_free_gb < 1.5:
        warnings.append(f"LOW_RAM: Only {ram_free_gb} GB free.")
    if disk_free_gb < 5.0:
        warnings.append(f"LOW_DISK: Only {disk_free_gb} GB free on C:.")

    checks = {
        "python_ok": sys.version_info >= (3, 10),
        "node_ok": shutil.which("node") is not None,
        "git_ok": shutil.which("git") is not None,
        "ffmpeg_ok": shutil.which("ffmpeg") is not None,
        "ffprobe_ok": shutil.which("ffprobe") is not None,
        "chrome_ok": Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe").exists(),
        "master_skill_ok": (ROOT / ".agents" / "skills" / "ar-isp" / "SKILL.md").exists(),
        "cs_skill_ok": Path("C:/Users/antua/.gemini/config/plugins/cs/skills/cs/SKILL.md").exists(),
        "hyperframes_runner_ok": (ROOT / "engines" / "hyperframes" / "render_html_video.py").exists(),
        "remotion_refs_ok": Path("C:/Users/antua/.gemini/config/skills/remotion-video/references").is_dir(),
        "motion_rules_ok": (ROOT / "engines" / "remotion" / "motion_design_source.md").exists(),
        "bangla_fonts_ok": (
            (ROOT / "assets" / "fonts" / "HindSiliguri-Bold.ttf").exists()
            and (ROOT / "assets" / "fonts" / "NotoSansBengali.ttf").exists()
        ),
        "gsap_local_ok": (ROOT / "assets" / "vendor" / "gsap.min.js").exists(),
        "colab_notebook_ok": (ROOT / "colab" / "ar_isp_motion_graphics.ipynb").exists(),
        "all_4_templates_ok": all(
            (ROOT / "templates" / m / "index.html").exists()
            for m in ("saas-ui", "dark-tech", "vector-documentary", "bangla-explainer")
        ),
        "no_blender_installed_policy": shutil.which("blender") is None,
    }

    return {
        "architecture": "AR-ISP v2.0 (2D Motion Graphics)",
        "status": "HEALTHY" if all(checks.values()) and not warnings else "WARNING",
        "platform": platform.platform(),
        "cpu_percent": cpu_pct,
        "ram_total_gb": round(vm.total / (1024 ** 3), 2),
        "ram_free_gb": ram_free_gb,
        "disk_free_gb": disk_free_gb,
        "checks": checks,
        "warnings": warnings,
    }


if __name__ == "__main__":
    print(json.dumps(check_health(), indent=2))
