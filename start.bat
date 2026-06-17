@echo off
echo Starting MedBridge Backend...
echo.

REM Activate virtual environment if it exists
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
)

REM Start the server
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

