@echo off
setlocal
REM Windows shim: cross-platform installer is install_vscode_extension.py
set "SCRIPT_DIR=%~dp0"
py -3 "%SCRIPT_DIR%install_vscode_extension.py" %*
set "RC=%ERRORLEVEL%"
if not "%RC%"=="0" pause
exit /b %RC%
