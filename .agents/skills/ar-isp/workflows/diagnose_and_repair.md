# Workflow: Diagnose and Repair

1. Check system health:
   ```powershell
   python scripts/system_health.py
   ```
2. Run diagnosis:
   ```powershell
   python scripts/diagnose.py
   ```
3. Run safe auto-repair (dry-run first if unsure):
   ```powershell
   python scripts/repair.py --dry-run
   python scripts/repair.py
   ```
4. Review `logs/error_log.md` and `logs/repair_history.md`.
5. Stop after 3 failed repair attempts for the same issue and present evidence to the user.
