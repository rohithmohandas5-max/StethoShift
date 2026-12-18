@echo off
cd /d "%~dp0"
if not exist .tmp mkdir .tmp
set TEMP=%CD%\.tmp
set TMP=%TEMP%
set PIP_CACHE_DIR=%CD%\.cache\pip
set HF_HOME=%CD%\.cache\huggingface
set TORCH_HOME=%CD%\.cache\torch
set XDG_CACHE_HOME=%CD%\.cache
set MPLCONFIGDIR=%CD%\.cache\mpl
set NUMBA_CACHE_DIR=%CD%\.cache\numba
set PYTHONPATH=%CD%\src
set PYTHONNOUSERSITE=1
