@echo off
chcp 65001 >nul
cd /d "%~dp0"

set "PYTHONDONTWRITEBYTECODE=1"
set "PYTHONUTF8=1"
set "THESIS_PY=%USERPROFILE%\.venvs\thesis_env\Scripts\python.exe"

if exist "%THESIS_PY%" (
    echo [thesis_env] Starting Academic Reading Card Hub via "%THESIS_PY%" ...
    "%THESIS_PY%" -B -m streamlit run "skills\academic_reading_card\scripts\card_hub_app.py"
) else (
    echo [WARN] Centralized thesis_env not found at "%THESIS_PY%", falling back to PATH python ...
    python -B -m streamlit run "skills\academic_reading_card\scripts\card_hub_app.py"
)
pause
