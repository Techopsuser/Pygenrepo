@echo off

REM Go to project folder
cd /d "C:\Users\Demouser1\genpy\sample_flask_vmss"

REM Activate env if exists (skip if you don't have venv)
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
)

REM Run Flask using python.exe
"C:\Users\pyuser1\AppData\Local\Programs\Python\Python311\python.exe" app.py

pause
