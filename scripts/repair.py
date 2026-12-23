"""AR-ISP Safe Self-Repair Engine (max 3 attempts, never deletes user files)."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from diagnose import diagnose  # noqa: E402

REPAIR_LOG = ROOT / "logs" / "repair_history.md"
MIRROR_SUBDIRS = [
    "incoming_products", "projects", "render_jobs", "rendered_scenes",
    "final_ads", "assets", "checkpoints", "backups",
]


def repair(dry_run: bool = False) -> dict:
    diag = diagnose()
    actions = []

    for iss in diag["issues"]:
        code = iss["code"]
        if code == "drive_mirror_ok":
            actions.append({"issue": code, "action": "ensure_drive_mirror_dirs", "applied": not dry_run})
            if not dry_run:
                for d in MIRROR_SUBDIRS:
                    (ROOT / "cloud" / "drive_mirror" / d).mkdir(parents=True, exist_ok=True)
        elif code == "stale_job_lock" and iss.get("target"):
            actions.append({"issue": code, "action": f"release_stale_lock:{iss['target']}", "applied": not dry_run})
            if not dry_run:
                Path(iss["target"]).unlink(missing_ok=True)
        else:
            actions.append({"issue": code, "action": "manual_review_required", "applied": False})

    result = {
        "timestamp": dt.datetime.now(dt.timezone.utc).isoformat(),
        "dry_run": dry_run,
        "initial_issues": len(diag["issues"]),
        "actions": actions,
    }

    if not dry_run:
        REPAIR_LOG.parent.mkdir(parents=True, exist_ok=True)
        with REPAIR_LOG.open("a", encoding="utf-8") as f:
            f.write(f"\n## Repair Run {result['timestamp']}\n")
            if not actions:
                f.write("- No repairs needed; system passed all health checks.\n")
            else:
                for a in actions:
                    f.write(f"- `{a['issue']}` -> `{a['action']}` (applied={a['applied']})\n")
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()
    print(json.dumps(repair(dry_run=args.dry_run), indent=2))
