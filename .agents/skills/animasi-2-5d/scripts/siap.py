#!/usr/bin/env python3
"""Check animation dependencies without installing or modifying anything."""
import importlib.util
import shutil
import subprocess
from pathlib import Path

missing = []
for module, package in [('numpy', 'numpy'), ('cv2', 'opencv-python-headless'), ('PIL', 'pillow')]:
    if importlib.util.find_spec(module) is None:
        missing.append('Python: ' + package)
for command in ('node', 'ffmpeg', 'ffprobe'):
    if not shutil.which(command):
        missing.append(command)
if shutil.which('node'):
    version = subprocess.run(['node', '--version'], capture_output=True, text=True).stdout.strip()
    try:
        if int(version.lstrip('v').split('.')[0]) < 18:
            missing.append('Node.js 18+')
    except ValueError:
        missing.append('Node.js 18+')
    result = subprocess.run(['node', str(Path(__file__).with_name('render.mjs')), '--chrome'], capture_output=True, text=True)
    if result.returncode:
        missing.append('Chrome/Chromium/Edge (or set CHROME)')
print('Dependensi siap' if not missing else 'Belum tersedia: ' + ', '.join(missing))
raise SystemExit(bool(missing))
