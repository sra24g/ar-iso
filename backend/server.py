"""AR-ISP v2.0 Lightweight Backend & Command Dashboard Server (2D Motion Graphics Architecture)."""
from __future__ import annotations

import json
import mimetypes
import shutil
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

import psutil

ROOT = Path(__file__).resolve().parent.parent
FRONTEND = ROOT / "frontend"
EXPORTS = ROOT / "exports"
TEMPLATES = ROOT / "templates"
sys.path.insert(0, str(ROOT / "core"))
from job_queue import list_jobs, summarize_jobs  # noqa: E402


def _read_tail(path: Path, max_chars: int = 2500) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="ignore")[-max_chars:]


def build_status_payload() -> dict:
    vm = psutil.virtual_memory()
    disk = shutil.disk_usage(str(ROOT))
    cpu_pct = psutil.cpu_percent(interval=0.1)
    ram_free = round(vm.available / (1024 ** 3), 2)
    disk_free = round(disk.free / (1024 ** 3), 2)
    hw_status = "OK" if (ram_free > 1.5 and disk_free > 5.0) else "CAUTION"

    skill_ok = (ROOT / ".agents" / "skills" / "ar-isp" / "SKILL.md").exists()
    cs_ok = (Path.home() / ".gemini" / "config" / "plugins" / "cs" / "skills" / "cs" / "SKILL.md").exists()
    colab_ok = (ROOT / "colab" / "ar_isp_motion_graphics.ipynb").exists()
    hf_runner_ok = (ROOT / "engines" / "hyperframes" / "render_html_video.py").exists()
    hind_ok = (ROOT / "assets" / "fonts" / "HindSiliguri-Bold.ttf").exists()
    noto_ok = (ROOT / "assets" / "fonts" / "NotoSansBengali.ttf").exists()
    remotion_refs = (Path.home() / ".gemini" / "config" / "skills" / "remotion-video" / "references").is_dir()

    exports = []
    if EXPORTS.exists():
        for mp4 in sorted(EXPORTS.glob("*.mp4"), key=lambda x: x.stat().st_mtime, reverse=True):
            exports.append({"name": mp4.name, "size_mb": round(mp4.stat().st_size / (1024 * 1024), 2)})

    projects = []
    for pdir in sorted((ROOT / "projects").glob("*")):
        meta = pdir / "render_meta.json"
        if meta.exists():
            try:
                d = json.loads(meta.read_text(encoding="utf-8"))
                projects.append({
                    "project_id": pdir.name,
                    "product_name": d.get("contract", {}).get("composition_id", pdir.name),
                    "style": d.get("render", {}).get("width", 1280),
                    "duration_seconds": d.get("contract", {}).get("duration_s", 12),
                    "qa_passed": d.get("qa_passed", False),
                })
            except Exception:
                continue

    components = [
        {"name": "HyperFrames Engine", "ok": hf_runner_ok, "status": "READY" if hf_runner_ok else "MISSING", "detail": "CLI 0.10.62 + Chrome CDP Runner (Apache-2.0)"},
        {"name": "Remotion References", "ok": remotion_refs, "status": "READY" if remotion_refs else "MISSING", "detail": "14 official modules cached (free <=3 team)"},
        {"name": "Motion Design Rules", "ok": (ROOT / "engines" / "remotion" / "motion_design_source.md").exists(), "status": "READY", "detail": "Spring, Bezier, stagger, 5-layer stack (MIT)"},
        {"name": "Bangla Fonts (HarfBuzz)", "ok": hind_ok and noto_ok, "status": "READY" if (hind_ok and noto_ok) else "MISSING", "detail": "Hind Siliguri + Noto Sans Bengali"},
        {"name": "FFmpeg / FFprobe", "ok": shutil.which("ffmpeg") is not None, "status": "READY" if shutil.which("ffmpeg") else "MISSING", "detail": "Video assembly, -14 LUFS, QA"},
        {"name": "Colab GPU Notebook", "ok": colab_ok, "status": "READY" if colab_ok else "MISSING", "detail": "Faster-Whisper Bangla timestamps"},
        {"name": "CS Computer Skill", "ok": cs_ok, "status": "INTEGRATED" if cs_ok else "MISSING", "detail": "Existing plugin v2.2.0 reused"},
        {"name": "Node.js / Python / Git", "ok": bool(shutil.which("node") and shutil.which("git")), "status": "READY", "detail": f"Python {sys.version.split()[0]}"},
    ]

    return {
        "architecture": "AR-ISP v2.0 · 2D Motion Graphics (HyperFrames + Remotion + FFmpeg)",
        "hardware": {
            "status": hw_status,
            "cpu_percent": cpu_pct,
            "ram_free_gb": ram_free,
            "ram_total_gb": round(vm.total / (1024 ** 3), 2),
            "ram_used_percent": vm.percent,
            "disk_free_gb": disk_free,
            "disk_used_percent": round((disk.used / disk.total) * 100, 1),
        },
        "skill_ready": skill_ok,
        "cs_skill_ready": cs_ok,
        "colab_notebook_ready": colab_ok,
        "components": components,
        "jobs": list_jobs(),
        "queue_summary": summarize_jobs(),
        "projects": projects,
        "exports": exports,
        "error_log": _read_tail(ROOT / "logs" / "error_log.md"),
        "repair_history": _read_tail(ROOT / "logs" / "repair_history.md"),
    }


class ARISPHandler(SimpleHTTPRequestHandler):
    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = unquote(parsed.path)

        if path == "/api/status":
            body = json.dumps(build_status_payload()).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if path.startswith("/exports/"):
            target = (EXPORTS / path.removeprefix("/exports/")).resolve()
            if EXPORTS.resolve() in target.parents and target.is_file():
                ctype = mimetypes.guess_type(str(target))[0] or "video/mp4"
                data = target.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", ctype)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
            self.send_error(404)
            return

        if path.startswith("/templates/") or path.startswith("/assets/"):
            target = (ROOT / path.lstrip("/")).resolve()
            if ROOT.resolve() in target.parents and target.is_file():
                ctype = mimetypes.guess_type(str(target))[0] or "application/octet-stream"
                data = target.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", ctype)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
            self.send_error(404)
            return

        if path in ("/", "/dashboard", "/dashboard.html"):
            target = FRONTEND / "dashboard.html"
        else:
            target = (FRONTEND / path.lstrip("/")).resolve()

        if FRONTEND.resolve() in target.parents and target.is_file():
            ctype = mimetypes.guess_type(str(target))[0] or "application/octet-stream"
            data = target.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        self.send_error(404)

    def log_message(self, format: str, *args) -> None:
        return


def main() -> None:
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8787
    server = ThreadingHTTPServer(("127.0.0.1", port), ARISPHandler)
    print(f"AR-ISP v2.0 Dashboard running at http://127.0.0.1:{port}/")
    server.serve_forever()


if __name__ == "__main__":
    main()
