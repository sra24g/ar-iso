# Self-Diagnosis, Self-Repair & CS Integration Protocol

1. Capture the exact error message, traceback, and exit code (or use the existing **CS Skill** `cs_inspect` / window screenshot when inspecting a GUI/browser error).
2. Log failure to `C:/ar-isp/logs/error_log.md`.
3. Run `python C:/ar-isp/scripts/diagnose.py`.
4. Review the safe repair plan; never delete user files, never modify Windows registry, never disable security/antivirus.
5. Apply safe repair via `python C:/ar-isp/scripts/repair.py` (maximum **3 attempts** per failure).
6. Re-verify via `python C:/ar-isp/scripts/system_health.py` and confirm outcome in `C:/ar-isp/logs/repair_history.md`.
7. Pause and ask the user if authentication, UAC/admin approval, paid API, or >3 failed attempts occur.

## Existing CS Skill Location
`C:/Users/antua/.gemini/config/plugins/cs/skills/cs/SKILL.md`
Do NOT install any duplicate computer-use software.
