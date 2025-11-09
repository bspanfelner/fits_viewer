# Windows Builds

Build-Skripte für Windows standalone .exe Versionen.

## 💻 Inhalt

### Build-Skripte
- `build_executable.bat` - Erstellt standalone FITSViewer.exe
- `build_debug.bat` - Debug-Version mit Konsole

### Launcher
- `fits_viewer.bat` - Batch-Launcher (mit Konsole)
- `fits_viewer.pyw` - Python-Launcher (ohne Konsole)

### Installation
- `install_windows.bat` - Installiert Abhängigkeiten & Datei-Assoziationen
- `install_standalone.bat` - Installation für .exe Version

### Konfiguration
- `fits_viewer.spec` - PyInstaller Konfiguration

## 🚀 Standalone .exe erstellen

### Voraussetzungen
- Python 3.8+ (nur für Build-Prozess)
- Windows 7 oder neuer

### Build-Prozess

```cmd
cd windows_builds
build_executable.bat
```

**Ausgabe:**
```
dist/FITSViewer.exe  (~150-250 MB)
```

**Dauer:** 3-5 Minuten

### Die .exe nutzt:
- ✅ KEINE Python-Installation erforderlich
- ✅ Alle Abhängigkeiten eingebettet
- ✅ Funktioniert auf jedem Windows-PC

## 🐛 Debug-Build

Falls die normale .exe nicht startet:

```cmd
build_debug.bat
```

Erstellt Version MIT Konsolenfenster für Fehlermeldungen.

## 📦 Distribution

```
FITS_Viewer_Standalone/
├── FITSViewer.exe
├── test_galaxy.fits
├── README.md
└── QUICK_START.txt
```

Als .zip verpacken und verteilen!

## 🔧 Für Entwickler

### Spec-File anpassen

`fits_viewer.spec`:
```python
# Icon hinzufügen
icon='path/to/icon.ico',

# Konsole aktivieren (Debug)
console=True,

# Kompression
upx=True,
```

### Neu builden nach Code-Änderungen

```cmd
pyinstaller --clean fits_viewer.spec
```

## 📚 Dokumentation

Siehe `../docs/`:
- `README_WINDOWS.md` - Windows-Anleitung
- `README_STANDALONE.md` - Ausführliche Build-Doku
- `TROUBLESHOOTING_PYINSTALLER.md` - Fehlerbehandlung
