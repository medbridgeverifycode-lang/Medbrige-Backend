@echo off
echo Installing MedBridge Backend Dependencies...
echo.

REM Upgrade pip first
python -m pip install --upgrade pip

REM Install with pre-built wheels (faster)
pip install fastapi uvicorn[standard] sqlalchemy alembic psycopg2-binary python-jose[cryptography] passlib[bcrypt] python-dotenv python-multipart pydantic[email] pydantic-settings

echo.
echo Installation complete!
echo.
echo Next steps:
echo 1. Update .env with your PostgreSQL credentials
echo 2. Create database: createdb medbridge
echo 3. Run migrations: alembic revision --autogenerate -m "initial" && alembic upgrade head
echo 4. Seed data: python seed_symptom_trees.py
echo 5. Start server: uvicorn main:app --reload
echo.
pause
