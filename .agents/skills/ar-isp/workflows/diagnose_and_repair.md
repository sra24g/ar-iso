# Workflow: Diagnose and Repair

1. Check system health:
   ```powershell
   python C:/ar-isp/scripts/system_health.py
   ```
2. Run diagnosis:
   ```powershell
   python C:/ar-isp/scripts/diagnose.py
   ```
3. Run safe auto-repair (dry-run first if unsure):
   ```powershell
   python C:/ar-isp/scripts/repair.py --dry-run
   python C:/ar-isp/scripts/repair.py
   ```
4. Review `C:/ar-isp/logs/error_log.md` and `C:/ar-isp/logs/repair_history.md`.
5. Stop after 3 failed repair attempts for the same issue and present evidence to the user.
