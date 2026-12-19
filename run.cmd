@echo off
setlocal
call "%~dp0local.cmd"
if "%1"=="test" (
.venv\Scripts\python -m pytest -q
) else if "%1"=="app" (
.venv\Scripts\python -m streamlit run app.py --server.maxUploadSize=12 --server.address=127.0.0.1 --browser.gatherUsageStats=false
) else (
.venv\Scripts\python -m stethoshift %*
)
