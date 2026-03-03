@echo off
cd /d "D:\projects\NOVA AI"

REM Prefer project virtualenv Python if it exists
if exist ".venv\Scripts\python.exe" (
    set "PYTHON=.venv\Scripts\python.exe"
) else (
    set "PYTHON=python"
)

REM Run NOVA minimized and log output/errors to nova_log.txt
start "NOVA AI" /min %PYTHON% nova.py ^> nova_log.txt 2^>^&1
