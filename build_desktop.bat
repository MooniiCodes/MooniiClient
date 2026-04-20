@echo off
setlocal enabledelayedexpansion
echo ===================================================
echo   Moonii Desktop Builder (Optimized)
echo ===================================================

echo [1/2] Choose build mode:
echo  1. Fast Build (Creates a folder, much faster)
echo  2. Production Build (Creates a single EXE, slow)
set /p choice="Enter choice (1-2): "

set BUILD_OPTS=--standalone --windows-disable-console --enable-plugin=pyqt6 --windows-icon-from-ico=icon.ico --include-data-files=icon.png=icon.png --jobs=%NUMBER_OF_PROCESSORS% --lto=no

if "%choice%"=="2" (
    echo Mode: Production (Single EXE)
    set BUILD_OPTS=%BUILD_OPTS% --onefile
) else (
    echo Mode: Fast (Standalone Folder)
)

echo.
echo [2/2] Compiling with Nuitka...
echo Note: This uses all %NUMBER_OF_PROCESSORS% CPU cores.

:: Run compilation
python -m nuitka %BUILD_OPTS% --output-dir=dist desktop/app.py

if %errorlevel% eq 0 (
    echo.
    echo ===================================================
    echo   BUILD SUCCESSFUL!
    if "%choice%"=="2" (
        echo   Location: dist\app.exe
    ) else (
        echo   Location: dist\app.dist\ (Run app.exe inside)
    )
    echo ===================================================
) else (
    echo.
    echo BUILD FAILED!
)

pause
