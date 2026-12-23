@echo off
title Anukan - tutup jendela ini untuk berhenti
cd /d "%~dp0"
start "" /b cmd /c "timeout /t 3 >nul & start http://127.0.0.1:5000"
python app.py
pause