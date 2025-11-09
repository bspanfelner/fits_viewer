@echo off
REM FITS Viewer Windows Launcher
REM Startet den FITS Viewer unter Windows ohne zusätzliche Installation

setlocal

REM Setze Qt-Umgebungsvariablen für saubere Ausgabe
set QT_LOGGING_RULES=*.debug=false;qt.qpa.*=false
set MPLBACKEND=Qt5Agg

REM Finde Python (prüfe verschiedene übliche Namen)
where python >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    set PYTHON_CMD=python
    goto :found_python
)

where python3 >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    set PYTHON_CMD=python3
    goto :found_python
)

where py >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    set PYTHON_CMD=py
    goto :found_python
)

echo FEHLER: Python wurde nicht gefunden!
echo Bitte installieren Sie Python von https://www.python.org/downloads/
echo Stellen Sie sicher, dass Python zu PATH hinzugefuegt wurde.
pause
exit /b 1

:found_python
REM Hole Verzeichnis des Batch-Scripts
set SCRIPT_DIR=%~dp0

REM Starte den FITS Viewer
if "%~1"=="" (
    REM Keine Datei angegeben - öffne leeres Fenster
    %PYTHON_CMD% "%SCRIPT_DIR%fits_viewer.py"
) else (
    REM Datei wurde als Argument übergeben
    %PYTHON_CMD% "%SCRIPT_DIR%fits_viewer.py" %*
)

endlocal
