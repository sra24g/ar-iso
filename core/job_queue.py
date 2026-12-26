"""AR-ISO Atomic JSON Render Job Queue with file locking and max-3 retry policy."""
from __future__ import annotations

import datetime as dt
import json
import os
import time
import psutil
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
QUEUE_DIR = ROOT / "render_jobs"


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat()


def _atomic_write(path: Path, payload: dict[str, Any]) -> None:
    tmp = path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    os.replace(tmp, path)


def create_job(
    job_id: str,
    project_id: str,
    product_id: str,
    scene_id: str,
    output_directory: str,
    resolution: list[int],
    fps: int = 24,
    duration_seconds: float = 15,
    engine: str = "python_webgl_ffmpeg",
    quality_preset: str = "preview",
    chunk_size_frames: int = 48,
) -> dict[str, Any]:
    QUEUE_DIR.mkdir(parents=True, exist_ok=True)
    if _active_lock(QUEUE_DIR / f"{job_id}.lock"):
        raise RuntimeError(f"Job already claimed: {job_id}")
    job = {
        "job_id": job_id,
        "project_id": project_id,
        "product_id": product_id,
        "scene_id": scene_id,
        "engine": engine,
        "output_directory": output_directory,
        "frame_start": 1,
        "frame_end": round(duration_seconds * fps),
        "duration_seconds": duration_seconds,
        "resolution": resolution,
        "fps": fps,
        "quality_preset": quality_preset,
        "chunk_size_frames": chunk_size_frames,
        "status": "pending",
        "attempts": 0,
        "max_attempts": 3,
        "last_error": None,
        "worker": None,
        "created_at": _now(),
        "updated_at": _now(),
    }
    _atomic_write(QUEUE_DIR / f"{job_id}.json", job)
    return job


def _active_lock(path: Path) -> bool:
    if not path.exists():
        return False
    try:
        pid = int(path.read_text(encoding="ascii").split(":", 1)[0])
        if psutil.pid_exists(pid):
            return True
    except (OSError, ValueError):
        # The worker may still be writing its PID.
        if path.exists() and time.time() - path.stat().st_mtime < 7200:
            return True
    path.unlink(missing_ok=True)
    return False


def _acquire_lock(job_id: str) -> Path | None:
    lock_path = QUEUE_DIR / f"{job_id}.lock"
    if _active_lock(lock_path):
        return None
    try:
        fd = os.open(str(lock_path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.write(fd, f"{os.getpid()}:{_now()}".encode("utf-8"))
        os.close(fd)
        return lock_path
    except FileExistsError:
        return None


def claim_job(job_id: str, worker: str = "local_cpu") -> dict[str, Any] | None:
    lock = _acquire_lock(job_id)
    if not lock:
        return None
    path = QUEUE_DIR / f"{job_id}.json"
    if not path.exists():
        lock.unlink(missing_ok=True)
        return None
    job = json.loads(path.read_text(encoding="utf-8"))
    if job.get("status") not in ("pending", "failed"):
        lock.unlink(missing_ok=True)
        return None
    if job.get("attempts", 0) >= job.get("max_attempts", 3):
        lock.unlink(missing_ok=True)
        return None
    job["status"] = "processing"
    job["attempts"] = job.get("attempts", 0) + 1
    job["worker"] = worker
    job["updated_at"] = _now()
    _atomic_write(path, job)
    return job


def update_job_status(job_id: str, status: str, error: str | None = None, output_file: str | None = None) -> dict[str, Any]:
    path = QUEUE_DIR / f"{job_id}.json"
    job = json.loads(path.read_text(encoding="utf-8"))
    job["status"] = status
    job["last_error"] = error
    if output_file:
        job["output_file"] = output_file
    job["updated_at"] = _now()
    _atomic_write(path, job)
    (QUEUE_DIR / f"{job_id}.lock").unlink(missing_ok=True)
    return job


def list_jobs() -> list[dict[str, Any]]:
    QUEUE_DIR.mkdir(parents=True, exist_ok=True)
    out = []
    for p in sorted(QUEUE_DIR.glob("*.json")):
        try:
            out.append(json.loads(p.read_text(encoding="utf-8")))
        except Exception:
            continue
    return out


def summarize_jobs() -> dict[str, int]:
    jobs = list_jobs()
    return {
        "total": len(jobs),
        "pending": sum(1 for j in jobs if j.get("status") == "pending"),
        "processing": sum(1 for j in jobs if j.get("status") == "processing"),
        "completed": sum(1 for j in jobs if j.get("status") == "completed"),
        "failed": sum(1 for j in jobs if j.get("status") == "failed"),
        "paused": sum(1 for j in jobs if j.get("status") == "paused"),
    }
