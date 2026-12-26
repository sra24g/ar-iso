@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  uv venv --python 3.12 || goto error
)
.venv\Scripts\python.exe -c "import cv2,bs4,filelock,websockets,psutil,espeakng_loader,dotenv" 2>nul
if errorlevel 1 (
  uv pip install -r requirements.txt || goto error
)
.venv\Scripts\python.exe studio.py || goto error
exit /b 0
:error
echo Check uv, Python 3.12, Chrome and FFmpeg. See README.md.
pause
exit /b 1
