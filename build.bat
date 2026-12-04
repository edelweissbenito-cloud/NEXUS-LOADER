@echo off
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
    py -m pip install --upgrade pip pyinstaller
    if errorlevel 1 goto failed
    py -m PyInstaller --noconfirm --clean --onefile --windowed --name NexusLoader launcher.py
    if errorlevel 1 goto failed
    echo Build complete: dist\NexusLoader.exe
    pause
    exit /b 0
)
where python >nul 2>nul
if %errorlevel%==0 (
    python -m pip install --upgrade pip pyinstaller
    if errorlevel 1 goto failed
    python -m PyInstaller --noconfirm --clean --onefile --windowed --name NexusLoader launcher.py
    if errorlevel 1 goto failed
    echo Build complete: dist\NexusLoader.exe
    pause
    exit /b 0
)
echo Python is not installed or is not in PATH.
echo You can build the EXE without installing Python by using GitHub Actions.
echo See README.md for the simple upload steps.
pause
exit /b 1

:failed
echo Build failed. Read the error above.
pause
exit /b 1
