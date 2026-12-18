@echo off
setlocal
cd /d "%~dp0"
:home
echo StethoShift - synthetic demonstration
echo 1 Doctor  2 Storage  3 Metadata audit  4 Split budgets  5 Train demo  6 Dashboard  7 Tests  8 Rig simulation  9 Exit
choice /c 123456789
set action=%errorlevel%
if %action%==9 exit /b
if %action%==1 call run.cmd doctor
if %action%==2 call run.cmd storage
if %action%==3 call run.cmd audit
if %action%==4 call run.cmd splits
if %action%==5 call run.cmd smoke
if %action%==6 call run.cmd app
if %action%==7 call run.cmd test
if %action%==8 call run.cmd rig
pause
goto home
