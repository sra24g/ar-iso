"""AR-ISP Google Drive Mirror & Deduplication Manifest Helper."""
from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MIRROR_ROOT = ROOT / "cloud" / "drive_mirror"
MANIFEST = MIRROR_ROOT / "sync_manifest.json"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_manifest() -> dict[str, dict]:
    if MANIFEST.exists():
        try:
            return json.loads(MANIFEST.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def safe_stage_file(src: Path, bucket: str) -> dict:
    """Copy src into cloud/drive_mirror/<bucket>/ with SHA-256 duplicate avoidance."""
    dest_dir = MIRROR_ROOT / bucket
    dest_dir.mkdir(parents=True, exist_ok=True)
    digest = sha256_file(src)
    manifest = load_manifest()

    for rel_key, meta in manifest.items():
        if meta.get("sha256") == digest and (MIRROR_ROOT / rel_key).exists():
            return {"status": "skipped_duplicate", "path": str(MIRROR_ROOT / rel_key), "sha256": digest}

    dest = dest_dir / src.name
    if dest.exists():
        bdir = MIRROR_ROOT / "backups"
        bdir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(dest, bdir / f"{dest.stem}.bak{dest.suffix}")
    shutil.copy2(src, dest)
    rel = f"{bucket}/{src.name}"
    manifest[rel] = {"sha256": digest, "size_bytes": dest.stat().st_size}
    MANIFEST.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return {"status": "staged", "path": str(dest), "sha256": digest}


def verify_mirror() -> dict:
    required = [
        "incoming_products", "projects", "render_jobs", "rendered_scenes",
        "final_ads", "assets", "checkpoints", "backups",
    ]
    status = {d: (MIRROR_ROOT / d).is_dir() for d in required}
    return {"mirror_root": str(MIRROR_ROOT), "all_dirs_present": all(status.values()), "dirs": status}


if __name__ == "__main__":
    print(json.dumps(verify_mirror(), indent=2))
