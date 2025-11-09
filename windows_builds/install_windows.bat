@echo off
REM FITS Viewer Windows Installation
REM Installiert Python-Abhängigkeiten und registriert Datei-Assoziationen für .fits Dateien
REM ACHTUNG: Benötigt Administrator-Rechte für Datei-Assoziationen!

echo ============================================
echo FITS Viewer - Windows Installation
echo ============================================
echo.

REM Prüfe auf Administrator-Rechte
net session >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo WARNUNG: Dieses Script wird ohne Administrator-Rechte ausgefuehrt.
    echo Datei-Assoziationen koennen nicht eingerichtet werden.
    echo.
    echo Druecken Sie eine beliebige Taste, um nur die Python-Pakete zu installieren,
    echo oder brechen Sie ab und starten Sie das Script als Administrator.
    pause
    goto :install_packages
)

:install_packages
echo.
echo [1/3] Installiere Python-Pakete...
echo ============================================
echo.

REM Finde Python
where python >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    set PYTHON_CMD=python
    goto :found_python_install
)

where python3 >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    set PYTHON_CMD=python3
    goto :found_python_install
)

where py >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    set PYTHON_CMD=py
    goto :found_python_install
)

echo FEHLER: Python wurde nicht gefunden!
echo.
echo Bitte installieren Sie Python von https://www.python.org/downloads/
echo Waehlen Sie waehrend der Installation "Add Python to PATH"!
echo.
pause
exit /b 1

:found_python_install
echo Python gefunden: %PYTHON_CMD%
echo.

REM Aktualisiere pip
echo Aktualisiere pip...
%PYTHON_CMD% -m pip install --upgrade pip

REM Installiere benötigte Pakete
echo.
echo Installiere benoetigte Pakete:
echo - PyQt5 (GUI Framework)
echo - matplotlib (Plotting)
echo - numpy (Numerik)
echo - astropy (FITS Dateien)
echo.

%PYTHON_CMD% -m pip install PyQt5 matplotlib numpy astropy

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo FEHLER: Installation der Python-Pakete fehlgeschlagen!
    echo Bitte pruefen Sie die Fehlermeldungen oben.
    pause
    exit /b 1
)

echo.
echo Python-Pakete erfolgreich installiert!
echo.

REM Prüfe erneut auf Admin-Rechte für Datei-Assoziationen
net session >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo Datei-Assoziationen wurden NICHT eingerichtet (keine Admin-Rechte).
    echo Um FITS-Dateien per Doppelklick zu oeffnen, starten Sie dieses Script
    echo erneut als Administrator (Rechtsklick -^> Als Administrator ausfuehren).
    goto :end_success
)

:setup_file_associations
echo.
echo [2/3] Richte Datei-Assoziationen ein...
echo ============================================
echo.

REM Hole das aktuelle Verzeichnis
set SCRIPT_DIR=%~dp0
set PWY_PATH=%SCRIPT_DIR%fits_viewer.pyw

echo Registriere .fits und .fit Dateien mit FITS Viewer...
echo.

REM Erstelle Registry-Einträge für FITS-Dateien
reg add "HKEY_CLASSES_ROOT\.fits" /ve /d "FITSFile" /f >nul 2>&1
reg add "HKEY_CLASSES_ROOT\.fit" /ve /d "FITSFile" /f >nul 2>&1
reg add "HKEY_CLASSES_ROOT\.fts" /ve /d "FITSFile" /f >nul 2>&1

reg add "HKEY_CLASSES_ROOT\FITSFile" /ve /d "FITS Image File" /f >nul 2>&1
reg add "HKEY_CLASSES_ROOT\FITSFile\shell\open\command" /ve /d "pythonw.exe \"%PWY_PATH%\" \"%%1\"" /f >nul 2>&1

if %ERRORLEVEL% EQU 0 (
    echo Datei-Assoziationen erfolgreich eingerichtet!
    echo Sie koennen jetzt .fits Dateien per Doppelklick oeffnen.
) else (
    echo WARNUNG: Datei-Assoziationen konnten nicht eingerichtet werden.
)

:create_shortcuts
echo.
echo [3/3] Erstelle Desktop-Verknuepfung...
echo ============================================
echo.

REM Erstelle VBScript für Desktop-Verknüpfung
set VBS_SCRIPT=%TEMP%\create_shortcut.vbs
echo Set oWS = WScript.CreateObject("WScript.Shell") > %VBS_SCRIPT%
echo sLinkFile = oWS.SpecialFolders("Desktop") ^& "\FITS Viewer.lnk" >> %VBS_SCRIPT%
echo Set oLink = oWS.CreateShortcut(sLinkFile) >> %VBS_SCRIPT%
echo oLink.TargetPath = "pythonw.exe" >> %VBS_SCRIPT%
echo oLink.Arguments = """%PWY_PATH%""" >> %VBS_SCRIPT%
echo oLink.WorkingDirectory = "%SCRIPT_DIR%" >> %VBS_SCRIPT%
echo oLink.Description = "FITS File Viewer" >> %VBS_SCRIPT%
echo oLink.Save >> %VBS_SCRIPT%

cscript //nologo %VBS_SCRIPT%
del %VBS_SCRIPT%

if exist "%USERPROFILE%\Desktop\FITS Viewer.lnk" (
    echo Desktop-Verknuepfung erstellt: "FITS Viewer"
) else (
    echo Desktop-Verknuepfung konnte nicht erstellt werden.
)

:end_success
echo.
echo ============================================
echo Installation abgeschlossen!
echo ============================================
echo.
echo Sie koennen den FITS Viewer nun starten:
echo 1. Doppelklick auf eine .fits Datei
echo 2. Desktop-Verknuepfung "FITS Viewer"
echo 3. Ausfuehren von fits_viewer.bat oder fits_viewer.pyw
echo.
echo Viel Spass mit dem FITS Viewer!
echo.
pause
exit /b 0
