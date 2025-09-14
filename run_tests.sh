#!/bin/bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt pytest-html
pytest -v --tb=short --html=report.html
if command -v xdg-open &> /dev/null; then
    xdg-open report.html
elif command -v open &> /dev/null; then
    open report.html
fi
