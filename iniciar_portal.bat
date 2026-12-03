@echo off
chcp 65001 > nul
title Portal da Nova Casa - Servidor Local
echo ==================================================
echo   INICIANDO PORTAL DA NOVA CASA
echo   Solaris Condomínio - T3 Fração N
echo ==================================================
echo.
echo Abrindo navegador em http://localhost:8080 ...
start http://localhost:8080
echo.
echo Executando servidor local (prima Ctrl+C para encerrar)...
python server.py
pause
