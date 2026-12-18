@echo off
setlocal
call "%~dp0local.cmd"
.venv\Scripts\python -m stethoshift.acquisition %*
