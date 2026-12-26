"""AR-ISO Self-Diagnosis Engine."""
from __future__ import annotations

import datetime as dt
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from system_health import check_health  # noqa: E402

ERROR_LOG = ROOT / "logs" / "error_log.md"


def diagnose() -> dict:
    health = check_health()
    issues = []

    for key, ok in health["checks"].items():
        if not ok:
            issues.append({
                "code": key,
                "severity": "high" if key in ("ffmpeg_ok", "master_skill_ok", "frontend_ok") else "medium",
                "auto_repairable": key in ("drive_mirror_ok",),
                "message": f"Health check failed: {key}",
            })

    # Check stale locks (> 2 hours)
    for lk in (ROOT / "render_jobs").glob("*.lock"):
        age_s = time.time() - lk.stat().st_mtime
        if age_s > 7200:
            issues.append({
                "code": "stale_job_lock",
                "severity": "medium",
                "auto_repairable": True,
                "target": str(lk),
                "message": f"Stale lock detected ({int(age_s)}s old): {lk.name}",
            })

    # Check failed render jobs
    for jp in (ROOT / "render_jobs").glob("*.json"):
        try:
            j = json.loads(jp.read_text(encoding="utf-8"))
            if j.get("status") == "failed":
                issues.append({
                    "code": "failed_render_job",
                    "severity": "medium",
                    "auto_repairable": False,
                    "target": str(jp),
                    "message": f"Job {j.get('job_id')} failed: {j.get('last_error')}",
                })
        except Exception:
            issues.append({
                "code": "corrupt_job_json",
                "severity": "high",
                "auto_repairable": False,
                "target": str(jp),
                "message": f"Unreadable job JSON: {jp.name}",
            })

    report = {
        "timestamp": dt.datetime.now(dt.timezone.utc).isoformat(),
        "status": "OK" if not issues and not health["warnings"] else "ISSUES_FOUND",
        "health": health,
        "issues": issues,
    }

    if issues:
        ERROR_LOG.parent.mkdir(parents=True, exist_ok=True)
        with ERROR_LOG.open("a", encoding="utf-8") as f:
            f.write(f"\n## Diagnosis {report['timestamp']}\n")
            for iss in issues:
                f.write(f"- **[{iss['severity'].upper()}] `{iss['code']}`**: {iss['message']}\n")

    return report


if __name__ == "__main__":
    print(json.dumps(diagnose(), indent=2))
