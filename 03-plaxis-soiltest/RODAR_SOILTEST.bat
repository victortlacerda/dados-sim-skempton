@echo off
chcp 65001 >nul
title PLAXIS 3D SoilTest - campanha CU Skempton (nao feche)
cd /d "%~dp0"

set "PLX_PY=C:\ProgramData\Seequent\PLAXIS Python Distribution V3\python\python.exe"
set "PY=C:\Users\User\AppData\Local\Programs\Python\Python312\python.exe"
set "SENHA_ARQ=..\..\geo-dados-sim\senha_plaxis.txt"
set "PORTA=10000"

rem --- PLAXIS 3D Input (procura o executavel na pasta da Bentley)
set "PLX3="
for /r "C:\Program Files\Bentley" %%f in (Plaxis3DInput.exe Plaxis3DXInput.exe) do if not defined PLX3 if exist "%%f" set "PLX3=%%f"
if not defined PLX3 (echo [ERRO] Nao achei o Plaxis3DInput.exe em C:\Program Files\Bentley & pause & exit /b 1)
if not exist "%PLX_PY%"   (echo [ERRO] Python do PLAXIS nao encontrado: %PLX_PY% & pause & exit /b 1)
if not exist "%SENHA_ARQ%" (echo [ERRO] Senha do servidor nao encontrada em %SENHA_ARQ% & pause & exit /b 1)
echo PLAXIS 3D: %PLX3%

tasklist /fi "imagename eq Plaxis2DXInput.exe" | find /i "Plaxis2DXInput.exe" >nul
if not errorlevel 1 (
  echo.
  echo [ATENCAO] O PLAXIS 2D esta aberto ^(lote dos taludes?^). Ele usa a mesma porta 10000 e a licenca.
  echo Feche o PLAXIS 2D e pressione uma tecla, ou feche esta janela para cancelar.
  pause
)

tasklist /fi "imagename eq Plaxis3DInput.exe" | find /i "Plaxis3DInput.exe" >nul
if not errorlevel 1 (
  echo.
  echo [ATENCAO] Ja existe um PLAXIS 3D aberto. Ele pode estar com outra senha de servidor
  echo ^(foi o erro "failed to decrypt"^). Feche TODAS as janelas do PLAXIS 3D e pressione uma tecla.
  pause
  tasklist /fi "imagename eq Plaxis3DInput.exe" | find /i "Plaxis3DInput.exe" >nul
  if not errorlevel 1 (echo O PLAXIS 3D continua aberto. Feche e rode de novo. & pause & exit /b 1)
)

set /p PLAXIS_PASSWORD=<"%SENHA_ARQ%"
start "" "%PLX3%" --AppServerPort=%PORTA% --AppServerPassword=%PLAXIS_PASSWORD%
echo.
echo Clique em Continue no aviso de licenca do PLAXIS 3D e espere a janela abrir por completo.
echo Nao precisa criar projeto: o script cria um vazio.
echo Depois pressione uma tecla aqui. (34 linhas, 44 curvas; cada material abre o SoilTest uma vez.)
pause

"%PLX_PY%" rodar_campanha_skempton.py %PORTA%
set PLAXIS_PASSWORD=

echo.
echo == Analise (Af, Su, trajetorias, comparacao com o Python)
"%PY%" -c "import numpy, scipy, matplotlib" 2>nul || "%PY%" -m pip install --quiet numpy scipy matplotlib
"%PY%" analisar_skempton.py
for /f "delims=" %%d in ('dir /b /ad /o-n "soiltest_saida\campanha_*" 2^>nul') do (start "" "%~dp0soiltest_saida\%%d" & goto :fim)
:fim
pause
