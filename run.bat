@echo off
title Personal Expense Tracker

echo Starting Personal Expense Tracker...

if not exist ".venv\Scripts\activate.bat" (
    echo ERROR: Virtual environment not found!
    pause
    exit /b
)

call .venv\Scripts\activate.bat

streamlit run app.py

pause