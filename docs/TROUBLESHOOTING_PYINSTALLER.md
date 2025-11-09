# PyInstaller Fehlerbehebung - FITS Viewer

## 🐛 Häufige Fehler und Lösungen

### ❌ "Module 'pickle' not found" oder ähnliche Import-Fehler

**Problem:** PyInstaller hat ein benötigtes Modul ausgeschlossen oder nicht erkannt.

**Lösung:**

1. **Schnelle Fix:** Neu bauen mit korrigierter `fits_viewer.spec`
   ```cmd
   build_executable.bat
   ```

2. **Debug-Build erstellen** (zeigt genau welches Modul fehlt):
   ```cmd
   build_debug.bat
   ```
   Dann `dist\FITSViewer_Debug.exe` starten und Fehlermeldung lesen.

3. **Modul manuell hinzufügen** in `fits_viewer.spec`:
   ```python
   hidden_imports = [
       # ... existing imports ...
       'fehlendes_modul',  # Hier hinzufügen
   ]
   ```

**Häufig fehlende Module:**
- `pickle`, `copyreg`, `_pickle` (für Serialisierung)
- `collections`, `collections.abc` (für Datenstrukturen)
- `importlib`, `importlib.metadata` (für Paket-Infos)
- `copy` (für Object-Copies)

---

### ❌ "Failed to execute script fits_viewer"

**Problem:** Allgemeiner Fehler beim Start, Ursache unklar.

**Lösung:**

1. **Debug-Version bauen:**
   ```cmd
   build_debug.bat
   ```
   Zeigt detaillierte Fehlermeldungen im Konsolen-Fenster.

2. **Oder: Normale Version mit Konsole testen:**
   ```cmd
   pyinstaller --onefile --console fits_viewer.py
   dist\fits_viewer.exe
   ```

3. **Häufige Ursachen:**
   - Fehlende DLLs (installieren Sie Visual C++ Redistributable)
   - Antivirus blockiert (temporär deaktivieren)
   - Fehlendes Modul (siehe oben)

---

### ❌ "DLL load failed" oder "ImportError: DLL load failed"

**Problem:** Windows-DLL fehlt oder ist inkompatibel.

**Lösung:**

1. **Installieren Sie Visual C++ Redistributable:**
   - Für Python 3.8-3.12: [VC++ 2015-2022 Redistributable](https://aka.ms/vs/17/release/vc_redist.x64.exe)

2. **Clean Rebuild:**
   ```cmd
   rmdir /s /q build dist
   pyinstaller --clean fits_viewer.spec
   ```

3. **Prüfen Sie Python-Version:**
   ```cmd
   python --version
   ```
   Sollte 3.8 oder neuer sein.

---

### ❌ .exe ist zu groß (>300 MB)

**Problem:** Zu viele unnötige Module eingebettet.

**Lösung:**

1. **UPX Kompression aktivieren** (in `fits_viewer.spec`):
   ```python
   upx=True,
   upx_exclude=[],
   ```

2. **Mehr Module excluden:**
   ```python
   excludes=[
       'tkinter', 'unittest', 'pydoc', 'doctest',
       'email', 'http', 'urllib', 'xml',
       'test', 'tests', 'testing',
   ],
   ```

3. **Oder: Zwei-Datei-Modus** (schneller, aber zwei Dateien):
   ```python
   # In fits_viewer.spec ändern:
   exe = EXE(
       pyz,
       a.scripts,
       exclude_binaries=True,  # Ändere zu True
       ...
   )
   coll = COLLECT(exe, a.binaries, a.zipfiles, a.datas, 
                  name='FITSViewer')
   ```

---

### ❌ .exe startet langsam (>10 Sekunden)

**Problem:** Erste Extraktion dauert lange, Windows Defender scannt.

**Lösung:**

1. **Windows Defender Ausnahme hinzufügen:**
   - Windows Security → Virus & threat protection
   - → Manage settings → Add exclusion
   - → Folder → Wählen Sie `dist\` Ordner

2. **UPX deaktivieren** (schnellerer Start, größere Datei):
   ```python
   upx=False,
   ```

3. **Normal:** Erste Ausführung langsam, danach schneller (Cache)

---

### ❌ "Cannot find existing PyQt5 plugin directories"

**Problem:** PyQt5-Plugins nicht gefunden.

**Lösung:**

1. **Sammle PyQt5-Daten** in `fits_viewer.spec`:
   ```python
   from PyInstaller.utils.hooks import collect_data_files
   
   pyqt5_datas = collect_data_files('PyQt5')
   
   a = Analysis(
       ...,
       datas=astropy_datas + matplotlib_datas + pyqt5_datas,
       ...
   )
   ```

2. **Oder: Reinstall PyQt5:**
   ```cmd
   pip uninstall PyQt5
   pip install PyQt5
   ```

---

### ❌ Antivirus meldet Malware / Trojan

**Problem:** False-Positive wegen PyInstaller-Bootloader.

**Lösung:**

1. **Normal und harmlos** - PyInstaller-EXEs werden oft falsch erkannt

2. **Whitelist hinzufügen** in Antivirus

3. **Für Distribution: Code signieren**
   ```cmd
   # Benötigt Code-Signing Zertifikat (~$200/Jahr)
   signtool sign /f certificate.pfx /p password FITSViewer.exe
   ```

4. **Alternative: VirusTotal-Scan zeigen**
   - Upload zu virustotal.com
   - Teilen Sie den Scan-Link mit Usern

---

### ❌ "RecursionError: maximum recursion depth exceeded"

**Problem:** Zu viele verschachtelte Imports.

**Lösung:**

1. **Erhöhe Recursion-Limit** in `fits_viewer.spec`:
   ```python
   import sys
   sys.setrecursionlimit(5000)  # Default ist 1000
   ```

2. **Oder: Reduziere collect_submodules:**
   ```python
   # Statt:
   hidden_imports.extend(collect_submodules('astropy'))
   
   # Nur spezifisch:
   hidden_imports.extend([
       'astropy.io.fits',
       'astropy.wcs',
       'astropy.stats',
       'astropy.visualization',
   ])
   ```

---

### ❌ matplotlib-Plots zeigen nicht

**Problem:** matplotlib-Backend nicht korrekt eingebunden.

**Lösung:**

1. **Sammle matplotlib-Daten** (bereits in `fits_viewer.spec`):
   ```python
   matplotlib_datas = collect_data_files('matplotlib')
   ```

2. **Force Backend** im Code:
   ```python
   import matplotlib
   matplotlib.use('Qt5Agg')
   ```

3. **Hidden Import:**
   ```python
   'matplotlib.backends.backend_qt5agg',
   ```

---

## 🔧 Allgemeine Debug-Strategie

### Schritt 1: Debug-Build erstellen
```cmd
build_debug.bat
```

### Schritt 2: Mit Konsole testen
```cmd
dist\FITSViewer_Debug.exe test_galaxy.fits
```

### Schritt 3: Fehlermeldung lesen
- "ModuleNotFoundError: No module named 'xxx'" → Zu `hidden_imports` hinzufügen
- "DLL load failed" → Visual C++ Redistributable installieren
- "RecursionError" → `sys.setrecursionlimit()` erhöhen

### Schritt 4: fits_viewer.spec anpassen
```python
hidden_imports = [
    # Füge fehlendes Modul hinzu
    'fehlendes_modul',
]
```

### Schritt 5: Neu bauen
```cmd
build_executable.bat
```

---

## 📊 Build-Optionen Vergleich

| Option | Vorteile | Nachteile | Verwendung |
|--------|----------|-----------|------------|
| **--onefile** | Eine .exe | Langsamer Start | Distribution |
| **--onedir** | Schneller Start | Viele Dateien | Entwicklung |
| **console=False** | Sauber | Keine Fehler sichtbar | Release |
| **console=True** | Debug-Info | Konsole sichtbar | Debug |
| **upx=True** | Kleiner | Langsamer Build | Release |
| **upx=False** | Schneller Build | Größer | Debug |
| **debug=True** | Viele Logs | Sehr langsam | Troubleshoot |
| **debug=False** | Normal | Wenig Info | Release |

---

## 🆘 Wenn nichts hilft

### Letzte Rettung: Virtual Environment Build

```cmd
# 1. Erstelle frisches venv
python -m venv build_env
build_env\Scripts\activate

# 2. Installiere NUR benötigte Pakete
pip install PyQt5 matplotlib numpy astropy pyinstaller

# 3. Baue
pyinstaller fits_viewer.spec

# 4. Deaktiviere venv
deactivate
```

### Alternative: cx_Freeze statt PyInstaller

```cmd
pip install cx_Freeze
python setup.py build
```

---

## 📝 Checkliste vor Build

- [ ] Python 3.8+ installiert
- [ ] Alle Abhängigkeiten aktuell: `pip list --outdated`
- [ ] Visual C++ Redistributable installiert
- [ ] Antivirus temporär deaktiviert
- [ ] `fits_viewer.py` läuft direkt: `python fits_viewer.py`
- [ ] Genug Festplattenspeicher (>2 GB frei)
- [ ] Keine alten Build-Artefakte: `rmdir /s build dist`

---

## 🎯 Quick-Fix für häufigste Fehler

```python
# In fits_viewer.spec - Die "funktioniert-fast-immer" Konfiguration:

hidden_imports = [
    # Core PyQt5
    'PyQt5.QtCore', 'PyQt5.QtGui', 'PyQt5.QtWidgets',
    'PyQt5.sip',
    
    # matplotlib
    'matplotlib.backends.backend_qt5agg',
    'matplotlib.backends.backend_agg',
    
    # astropy
    'astropy.io.fits', 'astropy.wcs', 'astropy.stats',
    'astropy.visualization',
    
    # Standard library oft vergessen
    'pickle', 'copyreg', '_pickle',
    'copy', 'collections', 'collections.abc',
    'importlib', 'importlib.metadata',
    
    # scipy/numpy internals
    'numpy', 'numpy.core', 'numpy.core._methods',
    'scipy', 'scipy.stats',
    
    # Packaging
    'packaging', 'packaging.version',
]

excludes=[
    'tkinter',  # Nur wenn nicht verwendet
    'unittest', 'pydoc', 'doctest',
]

# WICHTIG: Nicht excluden wenn unsicher!
```

---

**Bei weiteren Problemen: Erstellen Sie ein GitHub Issue mit der kompletten Fehlermeldung aus der Debug-Version!**
