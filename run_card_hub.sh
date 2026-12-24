#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

export PYTHONDONTWRITEBYTECODE=1
export PYTHONUTF8=1
THESIS_PY="$HOME/.venvs/thesis_env/bin/python"

if [ -x "$THESIS_PY" ]; then
    echo "[thesis_env] Starting Academic Reading Card Hub via $THESIS_PY ..."
    exec "$THESIS_PY" -B -m streamlit run "skills/academic_reading_card/scripts/card_hub_app.py"
else
    echo "[WARN] Centralized thesis_env not found at $THESIS_PY, falling back to python3 ..."
    exec python3 -B -m streamlit run "skills/academic_reading_card/scripts/card_hub_app.py"
fi
