@echo off
chcp 65001 >nul
cd /d "%~dp0"
"C:\Users\User\AppData\Local\Programs\Python\Python312\python.exe" analisar_skempton.py %*
pause
