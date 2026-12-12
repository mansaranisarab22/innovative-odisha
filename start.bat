@echo off
cd /d "%~dp0"
if exist venv\Scripts\activate.bat call venv\Scripts\activate.bat
start "Backend" cmd /k python manage.py runserver
start "Frontend" cmd /k "cd frontend && npm run dev"
timeout /t 8 >nul
start http://localhost:5173