# FITS Viewer - Standalone Version erstellen

## 🎯 Standalone .exe ohne Python-Installation

Diese Anleitung zeigt, wie Sie eine **vollständig eigenständige .exe-Datei** erstellen, die auf **jedem Windows-PC ohne Python** läuft!

---

## 📦 Für Entwickler: Standalone Build erstellen

### Voraussetzungen (nur für den Build-Prozess)

- Python 3.8+ (NUR zum Bauen, nicht für die finale .exe!)
- Windows 7 oder neuer

### Schritt 1: Automatischer Build

Einfachste Methode - Ein Klick:

```cmd
build_executable.bat
```

**Was passiert:**
1. ✅ Installiert PyInstaller und alle Abhängigkeiten
2. ✅ Baut eine standalone FITSViewer.exe (~150-250 MB)
3. ✅ Erstellt Distributions-Paket in `FITS_Viewer_Standalone/`
4. ⏱️ Dauer: 3-5 Minuten

### Schritt 2: Testen

```cmd
cd dist
FITSViewer.exe
```

Oder mit einer Testdatei:

```cmd
FITSViewer.exe test_galaxy.fits
```

### Schritt 3: Verteilen

Der Ordner `FITS_Viewer_Standalone/` enthält alles Notwendige:

```
FITS_Viewer_Standalone/
├── FITSViewer.exe          ← Standalone executable
├── test_galaxy.fits        ← Beispiel-Datei
├── README.md               ← Benutzer-Anleitung
└── QUICK_START.txt         ← Schnellstart-Guide
```

**Einfach zippen und teilen!** 🚀

---

## 👥 Für End-Benutzer: Verwendung der Standalone Version

### ✨ Keine Installation erforderlich!

Die standalone `FITSViewer.exe` benötigt:
- ❌ **KEIN** Python
- ❌ **KEINE** pip-Pakete
- ❌ **KEINE** Bibliotheken
- ✅ **NUR** Windows 7+

### Verwendung

#### Methode 1: Direkt starten
1. Doppelklick auf `FITSViewer.exe`
2. Klick auf "Load FITS File"
3. Wählen Sie eine .fits Datei

#### Methode 2: Drag & Drop
1. FITS-Datei auf `FITSViewer.exe` ziehen
2. Fertig!

#### Methode 3: Datei-Assoziationen (optional)
1. Rechtsklick auf `install_standalone.bat` → "Als Administrator ausführen"
2. Danach: Doppelklick auf jede .fits Datei öffnet den Viewer

#### Methode 4: Kommandozeile
```cmd
FITSViewer.exe C:\Pfad\zu\image.fits
```

---

## 🔧 Technische Details

### Build-Konfiguration

Die `fits_viewer.spec` Datei konfiguriert:
- ✅ Einbettung aller Python-Bibliotheken
- ✅ PyQt5, matplotlib, numpy, astropy
- ✅ Keine Konsole (GUI-only Modus)
- ✅ UPX-Kompression für kleinere Dateigröße
- ✅ Hidden imports für dynamische Module

### Manuelle Build-Schritte

Falls Sie den Build anpassen möchten:

```cmd
# 1. Installiere Abhängigkeiten
pip install PyQt5 matplotlib numpy astropy pyinstaller

# 2. Baue mit Standard-Optionen
pyinstaller fits_viewer.spec

# 3. Oder mit eigenem Spec
pyinstaller --onefile --windowed --name FITSViewer fits_viewer.py
```

### Spec-File anpassen

In `fits_viewer.spec` können Sie ändern:

```python
# Icon hinzufügen
icon='path/to/icon.ico',

# Konsole aktivieren (für Debugging)
console=True,

# Kompression deaktivieren
upx=False,

# Name ändern
name='MeinFITSViewer',
```

---

## 📊 Vergleich: Python vs Standalone

| Feature | Python-Version | Standalone .exe |
|---------|---------------|-----------------|
| **Dateigröße** | ~10 MB | ~150-250 MB |
| **Startet Zeit** | 2-3 Sek | 3-5 Sek |
| **Benötigt Python** | ✅ Ja | ❌ Nein |
| **Installation** | pip install | Keine |
| **Updates** | pip upgrade | Neue .exe |
| **Portabel** | Nein | Ja |
| **Offline** | Mit venv | Vollständig |

---

## 🚀 Distribution Best Practices

### Für Wissenschaftliche Kollegen

1. **Erstellen Sie ein Release-Paket:**
   ```
   FITS_Viewer_v1.0_Standalone.zip
   ├── FITSViewer.exe
   ├── QUICK_START.txt
   ├── README.md
   └── Beispieldaten/
       ├── test_galaxy.fits
       └── test_spectrum.fits
   ```

2. **README.md sollte enthalten:**
   - Kurzbeschreibung
   - System-Anforderungen
   - Schnellstart-Anleitung
   - Feature-Liste
   - Kontakt/Support

3. **Optional: Digitale Signatur**
   ```cmd
   signtool sign /f certificate.pfx /p password FITSViewer.exe
   ```

### Für Software-Repositories

Erstellen Sie ein Installer mit **Inno Setup** oder **NSIS**:

```iss
[Setup]
AppName=FITS Viewer
AppVersion=1.0
DefaultDirName={pf}\FITS Viewer
DefaultGroupName=FITS Viewer
OutputBaseFilename=FITSViewer_Setup

[Files]
Source: "FITSViewer.exe"; DestDir: "{app}"
Source: "test_galaxy.fits"; DestDir: "{app}\examples"

[Icons]
Name: "{group}\FITS Viewer"; Filename: "{app}\FITSViewer.exe"
```

---

## 🐛 Fehlerbehebung

### Build-Probleme

#### "Module not found" während Build
```cmd
pip install --upgrade pyinstaller
pip install <fehlende_module>
```

#### .exe startet nicht
```cmd
# Baue mit Console-Modus zum Debuggen
pyinstaller --onefile --console fits_viewer.py
```

#### Zu groß (>300 MB)
```cmd
# Entferne ungenutzte Module in .spec
excludes=['tkinter', 'unittest', 'email', 'http', ...]
```

### Runtime-Probleme

#### "Failed to execute script"
- Antivirus deaktivieren während des Builds
- Windows Defender ausschließen

#### Langsamer Start
- Normal für erste Ausführung (temporäre Extraktion)
- Nachfolgende Starts sind schneller

#### "DLL not found"
- Rebuild mit: `pyinstaller --clean fits_viewer.spec`

---

## 📝 Maintenance

### Updates verteilen

1. **Version-Nummer in Code ändern**
2. **Neu bauen:** `build_executable.bat`
3. **Testen** mit verschiedenen FITS-Dateien
4. **Zippen** und verteilen

### Changelog pflegen

```
Version 1.1 (2025-11-08)
------------------------
- Fixed: HDU loading bug
- Added: Support for compressed FITS
- Improved: Startup time by 30%
```

---

## 🎓 Weiterführende Ressourcen

- **PyInstaller Docs:** https://pyinstaller.org/
- **FITS Standard:** https://fits.gsfc.nasa.gov/
- **Astropy:** https://www.astropy.org/

---

## ✅ Checkliste: Release vorbereiten

- [ ] Code getestet mit verschiedenen FITS-Dateien
- [ ] Version-Nummer aktualisiert
- [ ] `build_executable.bat` erfolgreich durchgelaufen
- [ ] FITSViewer.exe auf frischem Windows getestet
- [ ] README.md und QUICK_START.txt aktualisiert
- [ ] Changelog erstellt
- [ ] Distribution-Paket gezippt
- [ ] Optional: Digital signiert
- [ ] Uploaded zu Repository/Webseite

---

**Die standalone Version macht FITS Viewing zugänglich für jeden - ohne technische Hürden!** 🎉
