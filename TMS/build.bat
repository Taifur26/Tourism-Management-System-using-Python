@echo off
setlocal enabledelayedexpansion

echo Building Tourism Management System...
echo.

REM Get the directory where this script is located
set SCRIPT_DIR=%~dp0
echo Script directory: %SCRIPT_DIR%

REM Change to the script directory
cd /d "%SCRIPT_DIR%"

REM Check if the main Python file exists
if not exist "tms.py" (
    echo ERROR: tms.py not found in the current directory!
    echo Current directory: %CD%
    echo Please make sure all files are in the same directory.
    pause
    exit /b 1
)

REM Check if build_exe.py exists
if not exist "build_exe.py" (
    echo ERROR: build_exe.py not found in the current directory!
    echo Current directory: %CD%
    pause
    exit /b 1
)

REM Check if installer.iss exists
if not exist "installer.iss" (
    echo ERROR: installer.iss not found in the current directory!
    echo Current directory: %CD%
    pause
    exit /b 1
)

REM Find Python executable (not Windows Store version)
set PYTHON_CMD=
for /f "tokens=*" %%i in ('where python 2^>nul') do (
    echo %%i | findstr /C:"WindowsApps" >nul
    if errorlevel 1 set PYTHON_CMD=%%i
)

REM If not found in PATH, check common installation locations
if not defined PYTHON_CMD (
    echo Python not found in PATH. Checking common locations...
    for %%P in (
        "C:\Python312\python.exe"
        "C:\Python311\python.exe"
        "C:\Python310\python.exe"
        "C:\Python39\python.exe"
        "C:\Python38\python.exe"
        "C:\Program Files\Python312\python.exe"
        "C:\Program Files\Python311\python.exe"
        "C:\Program Files\Python310\python.exe"
        "C:\Program Files\Python39\python.exe"
        "C:\Program Files\Python38\python.exe"
        "%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
        "%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
        "%LOCALAPPDATA%\Programs\Python\Python310\python.exe"
        "%LOCALAPPDATA%\Programs\Python\Python39\python.exe"
        "%LOCALAPPDATA%\Programs\Python\Python38\python.exe"
    ) do (
        if exist %%P (
            set PYTHON_CMD=%%P
            echo Found Python at: %%P
        )
    )
)

REM If still not found, try using py launcher
if not defined PYTHON_CMD (
    echo Checking for Python launcher...
    py --version >nul 2>&1
    if not errorlevel 1 (
        set PYTHON_CMD=py
        echo Found Python launcher
    )
)

if not defined PYTHON_CMD (
    echo.
    echo ERROR: Python not found!
    echo.
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    echo.
    echo After installing Python, disable the Windows Store version:
    echo 1. Go to Settings ^> Apps ^> Advanced app settings ^> App execution aliases
    echo 2. Turn off the toggle for "Python" and "Python 3.x"
    echo.
    pause
    exit /b 1
)

echo Using Python at: %PYTHON_CMD%

REM Check if PyInstaller is installed
echo Checking for PyInstaller...
%PYTHON_CMD% -m pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo PyInstaller not found. Installing...
    %PYTHON_CMD% -m pip install --upgrade pip
    %PYTHON_CMD% -m pip install pyinstaller
    if errorlevel 1 (
        echo Failed to install PyInstaller!
        echo Trying alternative installation method...
        %PYTHON_CMD% -m pip install --user pyinstaller
        if errorlevel 1 (
            echo Failed to install PyInstaller with user flag too!
            pause
            exit /b 1
        )
    )
    echo PyInstaller installed successfully.
)

REM Step 1: Clean previous builds
echo Cleaning previous builds...
if exist dist rmdir /s /q dist
if exist build rmdir /s /q build
if exist installer rmdir /s /q installer
if exist *.spec del *.spec

REM Step 2: Build the executable
echo Building executable...
%PYTHON_CMD% build_exe.py
if errorlevel 1 (
    echo Failed to build executable!
    echo Trying direct PyInstaller command...
    %PYTHON_CMD% -m PyInstaller --name TMS --onefile --windowed --clean --noconfirm tms.py
    if errorlevel 1 (
        echo Direct PyInstaller command also failed!
        pause
        exit /b 1
    )
)

REM Check if executable was created
if not exist "dist\TMS.exe" (
    echo ERROR: Executable was not created!
    pause
    exit /b 1
)

echo Executable created successfully!

REM Step 3: Create the installer
echo Creating installer...
if exist "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" (
    "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss
) else if exist "C:\Program Files\Inno Setup 6\ISCC.exe" (
    "C:\Program Files\Inno Setup 6\ISCC.exe" installer.iss
) else if exist "C:\Program Files (x86)\Inno Setup 5\ISCC.exe" (
    "C:\Program Files (x86)\Inno Setup 5\ISCC.exe" installer.iss
) else if exist "C:\Program Files\Inno Setup 5\ISCC.exe" (
    "C:\Program Files\Inno Setup 5\ISCC.exe" installer.iss
) else (
    echo Inno Setup not found! Please install Inno Setup.
    echo The executable has been built successfully in the 'dist' directory.
    echo You can distribute the executable directly or install Inno Setup to create an installer.
    goto :success
)

if errorlevel 1 (
    echo Failed to create installer!
    echo The executable has been built successfully in the 'dist' directory.
    goto :success
)

:success
echo.
echo Build completed successfully!
if exist "installer\TourismManagementSystem-Setup.exe" (
    echo Installer is available in the 'installer' directory.
) else (
    echo Executable is available in the 'dist' directory.
)
pause