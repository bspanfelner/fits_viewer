@echo off
REM FITS Viewer - Standalone Executable Builder
REM Erstellt eine vollständig eigenständige .exe Datei ohne Python-Abhängigkeit
REM Der Benutzer benötigt KEIN installiertes Python!

echo ============================================
echo FITS Viewer - Standalone Build
echo ============================================
echo.
echo Dieser Build-Prozess erstellt eine eigenstaendige .exe Datei,
echo die OHNE installiertes Python auf jedem Windows-PC laeuft!
echo.
echo Geschaetzte Build-Zeit: 3-5 Minuten
echo Geschaetzte exe-Groesse: 150-250 MB
echo.
pause

REM Finde Python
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
echo.
echo Dieser Build-Prozess benoetigt Python NUR zum ERSTELLEN der .exe.
echo Die fertige .exe kann dann auf Systemen OHNE Python laufen.
echo.
echo Bitte installieren Sie Python von https://www.python.org/downloads/
pause
exit /b 1

:found_python
echo [1/5] Python gefunden: %PYTHON_CMD%
echo ============================================
echo.

REM Prüfe Python-Version
echo Pruefe Python-Version...
%PYTHON_CMD% --version
echo.

REM Installiere/Aktualisiere pip
echo [2/5] Aktualisiere pip...
echo ============================================
%PYTHON_CMD% -m pip install --upgrade pip
echo.

REM Installiere alle Abhängigkeiten
echo [3/5] Installiere Abhaengigkeiten...
echo ============================================
echo.
echo Installiere:
echo - PyQt5 (GUI)
echo - matplotlib (Visualisierung)
echo - numpy (Numerik)
echo - astropy (FITS)
echo - PyInstaller (Build-Tool)
echo.

%PYTHON_CMD% -m pip install PyQt5 matplotlib numpy astropy pyinstaller

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo FEHLER: Installation fehlgeschlagen!
    pause
    exit /b 1
)

echo.
echo Abhaengigkeiten erfolgreich installiert!
echo.

REM Räume alte Builds auf
echo [4/5] Raeume alte Builds auf...
echo ============================================
if exist "build" rmdir /s /q build
if exist "dist" rmdir /s /q dist
if exist "FITSViewer.exe" del FITSViewer.exe
echo Bereit fuer neuen Build.
echo.

REM Baue die executable
echo [5/5] Baue standalone .exe...
echo ============================================
echo.
echo Dies kann einige Minuten dauern...
echo Bitte haben Sie Geduld!
echo.

%PYTHON_CMD% -m PyInstaller fits_viewer.spec

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo FEHLER: Build fehlgeschlagen!
    echo Bitte pruefen Sie die Fehlermeldungen oben.
    pause
    exit /b 1
)

REM Prüfe ob die .exe erstellt wurde
if not exist "dist\FITSViewer.exe" (
    echo.
    echo FEHLER: FITSViewer.exe wurde nicht erstellt!
    echo Bitte pruefen Sie die Build-Logs.
    pause
    exit /b 1
)

REM Kopiere die .exe ins Hauptverzeichnis
echo.
echo Kopiere FITSViewer.exe...
copy "dist\FITSViewer.exe" "FITSViewer.exe"

REM Erstelle Distributions-Ordner
echo.
echo Erstelle Distributions-Paket...
if not exist "FITS_Viewer_Standalone" mkdir "FITS_Viewer_Standalone"
copy "dist\FITSViewer.exe" "FITS_Viewer_Standalone\"
copy "test_galaxy.fits" "FITS_Viewer_Standalone\" 2>nul
copy "README_WINDOWS.md" "FITS_Viewer_Standalone\README.md" 2>nul

REM Erstelle Quick-Start Anleitung
echo Creating Quick Start Guide...
(
echo FITS Viewer - Standalone Version
echo ================================
echo.
echo Diese Version benoetigt KEIN installiertes Python!
echo.
echo VERWENDUNG:
echo -----------
echo 1. Doppelklick auf FITSViewer.exe
echo 2. Klicken Sie "Load FITS File" und waehlen Sie eine .fits Datei
echo.
echo ODER:
echo.
echo 1. Ziehen Sie eine .fits Datei auf FITSViewer.exe
echo.
echo FEATURES:
echo ---------
echo - 17 Colormaps
echo - 5 Stretch-Algorithmen
echo - Zoom ^& Pan
echo - FITS Header Anzeige
echo - Statistiken ^& Histogram
echo - WCS Koordinaten
echo.
echo ERSTE SCHRITTE:
echo ---------------
echo Testen Sie mit der mitgelieferten test_galaxy.fits Datei!
echo.
echo SYSTEM-ANFORDERUNGEN:
echo ---------------------
echo - Windows 7 oder neuer
echo - 4 GB RAM mindestens
echo - Keine Python-Installation erforderlich!
echo.
echo Bei Problemen: Starten Sie FITSViewer.exe von der Kommandozeile
echo um Fehlermeldungen zu sehen.
) > "FITS_Viewer_Standalone\QUICK_START.txt"

echo.
echo ============================================
echo BUILD ERFOLGREICH!
echo ============================================
echo.
echo Die standalone .exe wurde erstellt:
echo.
echo   dist\FITSViewer.exe  (ca. %~z1 Bytes)
echo.
echo Distributions-Paket:
echo   FITS_Viewer_Standalone\
echo   ^|-- FITSViewer.exe
echo   ^|-- test_galaxy.fits
echo   ^|-- README.md
echo   ^|-- QUICK_START.txt
echo.
echo Sie koennen den gesamten Ordner "FITS_Viewer_Standalone"
echo auf andere Windows-PCs kopieren - OHNE Python-Installation!
echo.
echo TESTEN:
echo -------
echo 1. Doppelklick auf dist\FITSViewer.exe
echo 2. Oder: FITSViewer.exe test_galaxy.fits
echo.
echo VERTEILEN:
echo ----------
echo Komprimieren Sie "FITS_Viewer_Standalone" zu einer .zip Datei
echo und teilen Sie diese mit anderen Benutzern!
echo.
echo AUFRAUMEN (optional):
echo ---------------------
echo Die Ordner "build" und "__pycache__" koennen geloescht werden.
echo.
pause
exit /b 0
