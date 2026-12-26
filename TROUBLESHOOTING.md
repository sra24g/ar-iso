# AR-ISO Troubleshooting & Recovery

## Quick Health Check
```powershell
python C:\ar-iso\scripts\system_health.py
python C:\ar-iso\scripts\diagnose.py
python C:\ar-iso\scripts\repair.py --dry-run
```

## Common Issues

| Symptom | Cause | Safe Fix |
| --- | --- | --- |
| Three.js viewport blank | Offline CDN or WebGL disabled | Check internet (`threejs.org`), enable hardware acceleration in Chrome, close extra tabs |
| Low FPS in 3D Studio | Intel HD 5500 saturation | Enable **Adaptive Eco Mode**, lower particles slider to `0–24`, close other WebGL tabs |
| Low RAM warning | Free RAM < 1.5 GB | Close unused browser tabs/apps; pause local renders |
| Low Disk warning | Free C: < 5 GB | Move completed old exports to Google Drive manually (AR-ISO never deletes user files automatically) |
| Stale `.lock` file in `render_jobs/` | Interrupted process | Run `python C:\ar-iso\scripts\repair.py` to release locks > 2 hours old |
| Colab disconnected mid-job | Free tier runtime timeout | Reopen notebook, re-mount Drive manually, run Cell 4 to resume from `checkpoints/` |
| FFmpeg encode error | Missing codec or invalid path | Verify `ffmpeg -version` and inspect `C:\ar-iso\logs\error_log.md` |

## Logs
- `C:/ar-iso/logs/error_log.md`
- `C:/ar-iso/logs/repair_history.md`
- `C:/ar-iso/logs/system_report.md`
