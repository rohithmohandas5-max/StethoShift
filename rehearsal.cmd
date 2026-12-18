@echo off
setlocal
cd /d "%~dp0"
echo Synthetic rehearsal A - two CPU threads, one seed, matched full and common training.
echo Estimate 25-50 minutes, allow 5 GiB above the 35 GiB free reserve. No physical audio.
if "%~1"=="" (
  call run.cmd wave --family A --profile WAVE_REHEARSAL --research-training
) else (
  call run.cmd wave --family A --profile WAVE_REHEARSAL --research-training --resume "%~1"
)
exit /b %errorlevel%
