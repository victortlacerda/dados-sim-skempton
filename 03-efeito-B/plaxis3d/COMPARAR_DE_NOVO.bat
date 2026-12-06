@echo off
chcp 65001 >nul
set PYTHONIOENCODING=utf-8
cd /d "%~dp0"
"C:\ProgramData\Seequent\PLAXIS Python Distribution V3\python\python.exe" comparar_b.py
pause
