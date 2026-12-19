@echo off
setlocal
call "%~dp0local.cmd"
powershell -NoProfile -Command "if ((Get-PSDrive (Get-Location).Drive.Name).Free -lt 41GB -or (Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory -lt 3145728) {exit 1}" || exit /b 1
if not exist .venv\Scripts\python.exe py -3.12 -m venv .venv
if errorlevel 1 exit /b 1
.venv\Scripts\python -m pip install --timeout 180 --only-binary=:all: -r requirements.txt || exit /b 1
.venv\Scripts\python -m pip check
