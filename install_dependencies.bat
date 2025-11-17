@echo off
echo ========================================
echo  Meeting Minutes AI - Install Dependencies
echo ========================================
echo.
echo Installing required packages...
echo.

cd /d "%~dp0"
pip install -r requirements.txt

echo.
echo ========================================
if %ERRORLEVEL% EQU 0 (
    echo ✅ Installation completed successfully!
    echo.
    echo You can now run the app with:
    echo   streamlit run app.py
    echo.
    echo Or simply run:
    echo   run_app.bat
) else (
    echo ❌ Installation failed!
    echo Please check the error messages above.
)
echo ========================================
pause
