@echo off
REM FITS Viewer - Debug Build (mit Konsole für Fehlermeldungen)
REM Nützlich zum Debuggen wenn die normale .exe nicht startet

echo ============================================
echo FITS Viewer - Debug Build
echo ============================================
echo.
echo Dieser Build erstellt eine .exe MIT Konsolenfenster,
echo sodass Sie Fehlermeldungen sehen koennen.
echo.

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
pause
exit /b 1

:found_python
echo Python gefunden: %PYTHON_CMD%
echo.

REM Stelle sicher dass PyInstaller installiert ist
echo Pruefe PyInstaller...
%PYTHON_CMD% -m pip show pyinstaller >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo PyInstaller nicht gefunden. Installiere...
    %PYTHON_CMD% -m pip install pyinstaller
)

REM Räume alte Debug-Builds auf
echo.
echo Raeume alte Builds auf...
if exist "build" rmdir /s /q build
if exist "dist\FITSViewer_Debug.exe" del "dist\FITSViewer_Debug.exe"

REM Erstelle Debug-Spec
echo.
echo Erstelle Debug-Build-Konfiguration...
echo # -*- mode: python ; coding: utf-8 -*- > fits_viewer_debug.spec
echo block_cipher = None >> fits_viewer_debug.spec
echo. >> fits_viewer_debug.spec
echo from PyInstaller.utils.hooks import collect_data_files, collect_submodules >> fits_viewer_debug.spec
echo. >> fits_viewer_debug.spec
echo astropy_datas = collect_data_files('astropy') >> fits_viewer_debug.spec
echo matplotlib_datas = collect_data_files('matplotlib') >> fits_viewer_debug.spec
echo. >> fits_viewer_debug.spec
echo hidden_imports = [ >> fits_viewer_debug.spec
echo     'PyQt5.QtCore', 'PyQt5.QtGui', 'PyQt5.QtWidgets', >> fits_viewer_debug.spec
echo     'matplotlib.backends.backend_qt5agg', >> fits_viewer_debug.spec
echo     'astropy.io.fits', 'astropy.wcs', 'astropy.stats', 'astropy.visualization', >> fits_viewer_debug.spec
echo     'numpy', 'scipy', 'PIL', >> fits_viewer_debug.spec
echo     'packaging', 'packaging.version', 'packaging.specifiers', 'packaging.requirements', >> fits_viewer_debug.spec
echo     'pickle', 'copyreg', '_pickle', 'copy', 'collections', 'collections.abc', >> fits_viewer_debug.spec
echo     'importlib', 'importlib.metadata', >> fits_viewer_debug.spec
echo ] >> fits_viewer_debug.spec
echo hidden_imports.extend(collect_submodules('astropy')) >> fits_viewer_debug.spec
echo hidden_imports.extend(collect_submodules('scipy')) >> fits_viewer_debug.spec
echo. >> fits_viewer_debug.spec
echo a = Analysis(['fits_viewer.py'], >> fits_viewer_debug.spec
echo     pathex=[], >> fits_viewer_debug.spec
echo     binaries=[], >> fits_viewer_debug.spec
echo     datas=astropy_datas + matplotlib_datas, >> fits_viewer_debug.spec
echo     hiddenimports=hidden_imports, >> fits_viewer_debug.spec
echo     hookspath=[], >> fits_viewer_debug.spec
echo     hooksconfig={}, >> fits_viewer_debug.spec
echo     runtime_hooks=[], >> fits_viewer_debug.spec
echo     excludes=['tkinter', 'unittest', 'pydoc', 'doctest'], >> fits_viewer_debug.spec
echo     win_no_prefer_redirects=False, >> fits_viewer_debug.spec
echo     win_private_assemblies=False, >> fits_viewer_debug.spec
echo     cipher=block_cipher, >> fits_viewer_debug.spec
echo     noarchive=False) >> fits_viewer_debug.spec
echo. >> fits_viewer_debug.spec
echo pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher) >> fits_viewer_debug.spec
echo. >> fits_viewer_debug.spec
echo exe = EXE(pyz, a.scripts, a.binaries, a.zipfiles, a.datas, [], >> fits_viewer_debug.spec
echo     name='FITSViewer_Debug', >> fits_viewer_debug.spec
echo     debug=True, >> fits_viewer_debug.spec
echo     bootloader_ignore_signals=False, >> fits_viewer_debug.spec
echo     strip=False, >> fits_viewer_debug.spec
echo     upx=False, >> fits_viewer_debug.spec
echo     console=True, >> fits_viewer_debug.spec
echo     disable_windowed_traceback=False, >> fits_viewer_debug.spec
echo     argv_emulation=False, >> fits_viewer_debug.spec
echo     target_arch=None, >> fits_viewer_debug.spec
echo     codesign_identity=None, >> fits_viewer_debug.spec
echo     entitlements_file=None) >> fits_viewer_debug.spec

echo.
echo Baue Debug-Version (MIT Konsole)...
echo Dies kann einige Minuten dauern...
echo.

%PYTHON_CMD% -m PyInstaller fits_viewer_debug.spec

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo FEHLER: Build fehlgeschlagen!
    pause
    exit /b 1
)

if not exist "dist\FITSViewer_Debug.exe" (
    echo.
    echo FEHLER: FITSViewer_Debug.exe wurde nicht erstellt!
    pause
    exit /b 1
)

echo.
echo ============================================
echo Debug-Build erfolgreich!
echo ============================================
echo.
echo Die Debug-Version wurde erstellt:
echo   dist\FITSViewer_Debug.exe
echo.
echo Diese Version zeigt ein Konsolen-Fenster mit allen
echo Fehlermeldungen und Debug-Informationen.
echo.
echo TESTEN:
echo -------
echo   dist\FITSViewer_Debug.exe test_galaxy.fits
echo.
echo Fehlermeldungen werden im Konsolen-Fenster angezeigt!
echo.
pause
exit /b 0
