@echo off
REM FITS Viewer - Standalone Installation
REM Installiert die standalone .exe Version mit Datei-Assoziationen
REM ACHTUNG: Benötigt Administrator-Rechte für Datei-Assoziationen!

echo ============================================
echo FITS Viewer - Standalone Installation
echo ============================================
echo.
echo Diese Installation richtet Datei-Assoziationen ein,
echo sodass Sie FITS-Dateien per Doppelklick oeffnen koennen.
echo.

REM Prüfe ob FITSViewer.exe existiert
if not exist "FITSViewer.exe" (
    echo FEHLER: FITSViewer.exe wurde nicht gefunden!
    echo.
    echo Bitte stellen Sie sicher, dass Sie dieses Script aus dem
    echo Ordner mit FITSViewer.exe ausfuehren.
    echo.
    echo Falls Sie die .exe noch nicht gebaut haben, fuehren Sie
    echo zuerst build_executable.bat aus.
    echo.
    pause
    exit /b 1
)

REM Prüfe auf Administrator-Rechte
net session >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo WARNUNG: Dieses Script wird ohne Administrator-Rechte ausgefuehrt.
    echo.
    echo Ohne Admin-Rechte koennen keine Datei-Assoziationen eingerichtet werden.
    echo.
    echo Sie koennen trotzdem:
    echo 1. FITSViewer.exe direkt starten
    echo 2. FITS-Dateien auf FITSViewer.exe ziehen
    echo.
    echo Moechten Sie eine Desktop-Verknuepfung erstellen? (J/N)
    choice /C JN /N /M "Ihre Wahl: "
    if errorlevel 2 goto :end_without_admin
    if errorlevel 1 goto :create_shortcut_only
)

:setup_with_admin
echo.
echo [1/2] Richte Datei-Assoziationen ein...
echo ============================================
echo.

REM Hole das aktuelle Verzeichnis und exe-Pfad
set SCRIPT_DIR=%~dp0
set EXE_PATH=%SCRIPT_DIR%FITSViewer.exe

echo Registriere .fits, .fit und .fts Dateien...
echo.

REM Erstelle Registry-Einträge für FITS-Dateien
reg add "HKEY_CLASSES_ROOT\.fits" /ve /d "FITSFile" /f >nul 2>&1
reg add "HKEY_CLASSES_ROOT\.fit" /ve /d "FITSFile" /f >nul 2>&1
reg add "HKEY_CLASSES_ROOT\.fts" /ve /d "FITSFile" /f >nul 2>&1

reg add "HKEY_CLASSES_ROOT\FITSFile" /ve /d "FITS Image File" /f >nul 2>&1
reg add "HKEY_CLASSES_ROOT\FITSFile\DefaultIcon" /ve /d "\"%EXE_PATH%\",0" /f >nul 2>&1
reg add "HKEY_CLASSES_ROOT\FITSFile\shell\open\command" /ve /d "\"%EXE_PATH%\" \"%%1\"" /f >nul 2>&1

if %ERRORLEVEL% EQU 0 (
    echo Datei-Assoziationen erfolgreich eingerichtet!
    echo Sie koennen jetzt .fits Dateien per Doppelklick oeffnen.
) else (
    echo WARNUNG: Datei-Assoziationen konnten nicht eingerichtet werden.
)

:create_shortcut_with_admin
echo.
echo [2/2] Erstelle Desktop-Verknuepfung...
echo ============================================
echo.

goto :create_shortcut

:create_shortcut_only
echo.
echo Erstelle Desktop-Verknuepfung...
echo ============================================
echo.

:create_shortcut
REM Erstelle VBScript für Desktop-Verknüpfung
set VBS_SCRIPT=%TEMP%\create_fits_shortcut.vbs
echo Set oWS = WScript.CreateObject("WScript.Shell") > %VBS_SCRIPT%
echo sLinkFile = oWS.SpecialFolders("Desktop") ^& "\FITS Viewer.lnk" >> %VBS_SCRIPT%
echo Set oLink = oWS.CreateShortcut(sLinkFile) >> %VBS_SCRIPT%
echo oLink.TargetPath = "%EXE_PATH%" >> %VBS_SCRIPT%
echo oLink.WorkingDirectory = "%SCRIPT_DIR%" >> %VBS_SCRIPT%
echo oLink.Description = "FITS File Viewer (Standalone)" >> %VBS_SCRIPT%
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
echo FITS Viewer (Standalone) ist einsatzbereit!
echo.
echo VERWENDUNG:
echo -----------
echo 1. Doppelklick auf .fits/.fit/.fts Dateien
echo 2. Desktop-Verknuepfung "FITS Viewer"
echo 3. FITSViewer.exe direkt starten
echo 4. FITS-Dateien auf FITSViewer.exe ziehen
echo.
echo WICHTIG:
echo --------
echo Diese .exe funktioniert OHNE Python-Installation!
echo Sie koennen den gesamten Ordner auf andere PCs kopieren.
echo.
echo Viel Spass mit dem FITS Viewer!
echo.
pause
exit /b 0

:end_without_admin
echo.
echo ============================================
echo Setup abgebrochen
echo ============================================
echo.
echo Sie koennen FITSViewer.exe trotzdem verwenden:
echo 1. Direkt starten: Doppelklick auf FITSViewer.exe
echo 2. Mit Datei: FITS-Datei auf FITSViewer.exe ziehen
echo.
echo Fuer Datei-Assoziationen starten Sie das Script als Administrator.
echo.
pause
exit /b 0
