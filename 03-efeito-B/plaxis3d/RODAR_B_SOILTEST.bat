@echo off
setlocal
chcp 65001 >nul
set PYTHONIOENCODING=utf-8
title Efeito do B - campanha no PLAXIS SoilTest (nao feche)
cd /d "%~dp0"

set "PY=C:\ProgramData\Seequent\PLAXIS Python Distribution V3\python\python.exe"
set "SENHA_ARQ=..\..\..\geo-dados-sim\senha_plaxis.txt"
set "PLAXIS_PORTA=10000"

set "PLX3="
for /r "C:\Program Files\Bentley" %%f in (Plaxis3DInput.exe Plaxis3DXInput.exe) do if not defined PLX3 if exist "%%f" set "PLX3=%%f"
if not defined PLX3 (echo [ERRO] Nao achei o Plaxis3DInput.exe em C:\Program Files\Bentley & pause & exit /b 1)
if not exist "%PY%" (echo [ERRO] Python do PLAXIS nao encontrado: %PY% & pause & exit /b 1)
if not exist "%SENHA_ARQ%" (echo [ERRO] Senha do servidor nao encontrada em %SENHA_ARQ% & pause & exit /b 1)

echo ============================================================
echo   EFEITO DO B DE SKEMPTON - 26 triaxiais CU no SoilTest
echo ============================================================
echo  O script abre o PLAXIS 3D sozinho, com a senha do senha_plaxis.txt,
echo  e cria um projeto vazio. Cada material abre e fecha uma janela do SoilTest.
echo.

for %%p in (Plaxis2DXInput.exe Plaxis3DInput.exe) do (
  tasklist /fi "imagename eq %%p" | find /i "%%p" >nul
  if not errorlevel 1 (
    echo [ATENCAO] %%p esta aberto. Feche TODAS as janelas do PLAXIS ^(2D e 3D^) e pressione uma tecla.
    echo Um PLAXIS aberto antes, com outra senha, causa o erro "failed to decrypt".
    pause
  )
)
tasklist /fi "imagename eq Plaxis3DInput.exe" | find /i "Plaxis3DInput.exe" >nul
if not errorlevel 1 (echo O PLAXIS 3D continua aberto. Feche e rode de novo. & pause & exit /b 1)

set /p PLAXIS_PASSWORD=<"%SENHA_ARQ%"
start "" "%PLX3%" --AppServerPort=%PLAXIS_PORTA% --AppServerPassword=%PLAXIS_PASSWORD%
echo Clique em Continue no aviso de licenca do PLAXIS 3D e espere a janela abrir por completo.
echo Nao precisa criar projeto. Depois pressione uma tecla aqui.
pause

"%PY%" rodar_campanha_B.py
set PLAXIS_PASSWORD=
echo.
pause
endlocal
