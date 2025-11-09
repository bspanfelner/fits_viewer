# FITS Viewer - Quick Start (Virtual Environment)

## ✅ Problem gelöst!

Das Virtual Environment wurde neu erstellt und alle Abhängigkeiten installiert.

---

## 🚀 Verwendung

### Option 1: Mit Aktivierungsskript (empfohlen)

```bash
# Aktiviere venv und zeige Status
source activate_venv.sh

# Danach:
python fits_viewer.py
python fits_viewer.py test_galaxy.fits
```

### Option 2: Manuell aktivieren

```bash
# Aktivieren
source .venv/bin/activate

# Verwenden
python fits_viewer.py test_galaxy.fits

# Deaktivieren (wenn fertig)
deactivate
```

### Option 3: Direkt mit venv-Python

```bash
# Ohne Aktivierung
.venv/bin/python fits_viewer.py test_galaxy.fits
```

---

## 📦 Installierte Pakete

Die folgenden Pakete wurden installiert:

- **PyQt5** 5.15.11 - GUI Framework
- **matplotlib** 3.10.7 - Plotting
- **numpy** 2.3.4 - Numerische Berechnungen
- **astropy** 7.1.1 - FITS Dateien

---

## 🔧 Wartung

### Pakete aktualisieren

```bash
source .venv/bin/activate
pip install --upgrade PyQt5 matplotlib numpy astropy
```

### Neue Pakete hinzufügen

```bash
source .venv/bin/activate
pip install <paket-name>
```

### requirements.txt verwenden

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

---

## 🐛 Fehlerbehebung

### "venv/bin/python not found"

Das venv wurde neu erstellt. Problem behoben! ✅

### venv neu erstellen (falls nötig)

```bash
# Altes löschen
rm -rf .venv

# Neu erstellen
python3 -m venv .venv

# Aktivieren und installieren
source .venv/bin/activate
pip install -r requirements.txt
```

### Import-Fehler

Stellen Sie sicher, dass das venv aktiviert ist:
```bash
which python
# Sollte zeigen: /pfad/zu/fits_viewer_app/.venv/bin/python
```

---

## 💡 Tipps

### VS Code Integration

VS Code sollte automatisch das `.venv` erkennen. Falls nicht:

1. `Ctrl+Shift+P`
2. "Python: Select Interpreter"
3. Wählen Sie `./.venv/bin/python`

### Jupyter Notebook

Falls Sie Jupyter verwenden möchten:

```bash
source .venv/bin/activate
pip install jupyter ipykernel
python -m ipykernel install --user --name=fits-viewer --display-name="FITS Viewer"
```

---

## 📝 Was wurde getan

1. ✅ Altes/beschädigtes `.venv` entfernt
2. ✅ Neues Virtual Environment erstellt
3. ✅ pip auf neueste Version aktualisiert
4. ✅ Alle Abhängigkeiten installiert:
   - PyQt5, matplotlib, numpy, astropy
5. ✅ `activate_venv.sh` Skript erstellt
6. ✅ `requirements.txt` für einfache Installation

---

## 🎯 Nächste Schritte

```bash
# 1. Aktiviere venv
source .venv/bin/activate

# 2. Teste den Viewer
python fits_viewer.py test_galaxy.fits

# 3. Viel Spaß! 🎉
```

---

## 📚 Weitere Dokumentation

- `README_WINDOWS.md` - Windows-spezifische Anleitung
- `README_STANDALONE.md` - Standalone .exe erstellen
- `FOLDER_NAVIGATION.md` - Ordner-Navigation Features
- `TROUBLESHOOTING_PYINSTALLER.md` - PyInstaller Probleme

---

**Das Virtual Environment ist jetzt vollständig funktionsfähig!** 🚀
