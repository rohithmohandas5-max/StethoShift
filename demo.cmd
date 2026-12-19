@echo off
setlocal
call "%~dp0local.cmd"
.venv\Scripts\python -c "from stethoshift.showcase import load; load()" 2>nul || call three.cmd demo
if errorlevel 1 exit /b 1
call run.cmd app
