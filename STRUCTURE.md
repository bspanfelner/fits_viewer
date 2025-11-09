# FITS Viewer - Projekt-Struktur

Aufgeräumt am: 9. November 2025

## 📁 Verzeichnisstruktur

```
fits_viewer_app/              (1.7 MB gesamt)
│
├── fits_viewer.py            (27 KB) - 🎯 HAUPTANWENDUNG
├── requirements.txt          (332 B) - Python-Abhängigkeiten
├── README.md                 (8.3 KB) - Projekt-Übersicht
│
├── archive/                  (110 KB) - 📦 Alte Versionen
│   ├── fits_viewer_*.py     - Backup & experimentelle Versionen
│   └── README.md            - Was ist hier drin
│
├── docs/                     (48 KB) - 📚 Dokumentation
│   ├── README.md                    - Doku-Index
│   ├── README_WINDOWS.md            - Windows-Anleitung
│   ├── README_STANDALONE.md         - .exe Build
│   ├── FOLDER_NAVIGATION.md         - Ordner-Features
│   ├── TROUBLESHOOTING_PYINSTALLER.md - Build-Probleme
│   ├── VENV_LOCATION.md             - venv Struktur
│   └── VENV_SETUP.md                - venv Verwendung
│
├── linux_tools/              (22 KB) - 🐧 Linux/Unix
│   ├── README.md                    - Linux-Anleitung
│   ├── install_fits_viewer.sh       - Installer
│   ├── fits_viewer_silent           - Launcher
│   ├── fits-viewer.desktop          - Desktop-Entry
│   └── fits-viewer.xml              - MIME-Types
│
├── windows_builds/           (30 KB) - 💻 Windows .exe
│   ├── README.md                    - Build-Anleitung
│   ├── build_executable.bat         - Hauptbuild
│   ├── build_debug.bat              - Debug-Build
│   ├── fits_viewer.spec             - PyInstaller Config
│   ├── install_windows.bat          - Windows-Installer
│   └── *.bat, *.pyw                 - Launcher & Tools
│
└── tests/                    (1.4 MB) - 🧪 Tests & Daten
    ├── README.md                    - Test-Anleitung
    ├── test_galaxy.fits             - Beispiel-FITS (1.4 MB)
    ├── benchmark_performance.py     - Performance-Tests
    ├── test_startup.py              - Startup-Benchmark
    └── create_test_fits.py          - Test-Daten Generator
```

## 🎯 Schnellzugriff

### Ich will...

**...den FITS Viewer starten:**
```bash
python3 fits_viewer.py
python3 fits_viewer.py tests/test_galaxy.fits
```

**...auf Windows eine .exe bauen:**
```
→ windows_builds/
→ build_executable.bat ausführen
```

**...auf Linux installieren:**
```
→ linux_tools/
→ ./install_fits_viewer.sh ausführen
```

**...die Dokumentation lesen:**
```
→ docs/
→ README.md für Index
```

**...Tests ausführen:**
```
→ tests/
→ python test_startup.py
```

**...alte Versionen anschauen:**
```
→ archive/
(Nur zu Referenzzwecken)
```

## 📊 Statistiken

- **Gesamt:** 1.7 MB
- **Code (Hauptanwendung):** 27 KB
- **Dokumentation:** 48 KB
- **Test-Daten:** 1.4 MB
- **Archive:** 110 KB
- **Tools & Skripte:** 52 KB

## 🔍 Datei-Typen

| Typ | Anzahl | Beschreibung |
|-----|--------|--------------|
| `.py` | 11 | Python-Skripte |
| `.md` | 13 | Markdown-Dokumentation |
| `.bat` | 7 | Windows Batch-Skripte |
| `.sh` | 4 | Unix Shell-Skripte |
| `.fits` | 1 | Test-FITS-Datei |
| Andere | 6 | Config/Desktop-Dateien |

## 🧹 Aufräum-Aktionen

### Was wurde gemacht:

1. ✅ **Alte Versionen** → `archive/`
   - 6 alte .py Dateien
   
2. ✅ **Dokumentation** → `docs/`
   - 9 Markdown-Dateien
   
3. ✅ **Linux Tools** → `linux_tools/`
   - Installer, Launcher, Desktop-Dateien
   
4. ✅ **Windows Tools** → `windows_builds/`
   - Build-Skripte, Installer
   
5. ✅ **Test-Dateien** → `tests/`
   - Benchmarks, Test-FITS, Test-Skripte

6. ✅ **README-Dateien erstellt** in jedem Verzeichnis
   - Erklärt Inhalt und Verwendung

### Was blieb im Root:

- ✅ `fits_viewer.py` - Hauptanwendung
- ✅ `requirements.txt` - Abhängigkeiten
- ✅ `README.md` - Projekt-Übersicht

## 🎨 Vorteile der neuen Struktur

### Vorher:
```
fits_viewer_app/
├── 35+ Dateien gemischt
└── Unübersichtlich
```

### Nachher:
```
fits_viewer_app/
├── 3 Dateien im Root (klar!)
├── 5 organisierte Verzeichnisse
└── Jedes mit eigenem README
```

### Ergebnis:
- ✅ **Übersichtlicher** - Dateien nach Zweck gruppiert
- ✅ **Dokumentiert** - README in jedem Verzeichnis
- ✅ **Wartbar** - Einfach zu finden was man sucht
- ✅ **Professionell** - Standard-Projekt-Struktur

## 🚀 Nächste Schritte

```bash
# Testen ob alles funktioniert
python3 fits_viewer.py tests/test_galaxy.fits

# Dokumentation lesen
cat docs/README.md

# Windows Build (falls gewünscht)
cd windows_builds
# build_executable.bat (auf Windows)
```

## 📝 Wartung

### Neue Features hinzufügen:
```
→ Bearbeite: fits_viewer.py
→ Dokumentiere in: docs/
→ Teste mit: tests/
```

### Cleanup durchführen:
```bash
# __pycache__ entfernen
find . -type d -name __pycache__ -exec rm -rf {} +

# Oder mit git:
git clean -fdx
```

---

**Struktur ist jetzt sauber und organisiert! 🎉**
