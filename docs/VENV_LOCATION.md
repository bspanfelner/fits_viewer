# Virtual Environment - Struktur erklärt

## 📁 Warum ist .venv im Parent-Verzeichnis?

Das Virtual Environment (`.venv`) befindet sich in:
```
/home/smb/03_temp/04_Development/Python/.venv/
```

Nicht in:
```
/home/smb/03_temp/04_Development/Python/fits_viewer_app/.venv/
```

### Grund:

VS Code öffnet das **Workspace auf Python-Ebene**, nicht auf fits_viewer_app-Ebene.
Daher sucht VS Code das venv im Workspace-Root (`Python/`).

---

## 🔧 Verwendung

### Option 1: VS Code (Automatisch)

VS Code verwendet automatisch:
```
/home/smb/03_temp/04_Development/Python/.venv/bin/python
```

Konfiguriert in: `.vscode/settings.json`

### Option 2: Terminal aus fits_viewer_app/

```bash
# Aktivieren
source activate_venv.sh

# Oder manuell
source ../.venv/bin/activate
python fits_viewer.py test_galaxy.fits
```

### Option 3: Terminal aus Python/

```bash
# Aktivieren
source .venv/bin/activate

# FITS Viewer starten
python fits_viewer_app/fits_viewer.py
python fits_viewer_app/fits_viewer.py fits_viewer_app/test_galaxy.fits
```

---

## 📂 Verzeichnisstruktur

```
Python/                           ← Workspace Root
├── .venv/                        ← Virtual Environment (HIER!)
│   ├── bin/
│   │   └── python                ← Python Executable
│   └── lib/
│       └── python3.13/
│           └── site-packages/    ← Installierte Pakete
├── .vscode/
│   └── settings.json             ← VS Code Config (zeigt auf ../.venv)
├── fits_viewer_app/              ← Projekt-Ordner
│   ├── fits_viewer.py            ← Hauptanwendung
│   ├── activate_venv.sh          ← Aktiviert ../.venv
│   ├── requirements.txt
│   └── ...
├── pyRate/                       ← Andere Projekte (nutzen selbes venv)
└── PyTorchUltimateMaterial/
```

---

## ✅ Vorteile dieser Struktur

1. **Ein venv für alle Projekte** im Python-Workspace
   - fits_viewer_app
   - pyRate
   - Andere Skripte

2. **VS Code Integration** funktioniert automatisch
   - Debugger
   - IntelliSense
   - Test Explorer

3. **Weniger Duplikation**
   - Nur ein venv mit allen Paketen
   - Spart Speicherplatz (~500 MB pro venv)

---

## 🔄 Wenn Sie ein separates venv wollen

Falls Sie für fits_viewer_app ein eigenes venv möchten:

```bash
cd fits_viewer_app

# Erstelle lokales venv
python3 -m venv .venv

# Installiere Pakete
source .venv/bin/activate
pip install -r requirements.txt

# VS Code: Wähle diesen Interpreter
# Ctrl+Shift+P → "Python: Select Interpreter" 
# → "./venv/bin/python"
```

**Aber:** Der Workspace-weite Ansatz (aktuell) ist empfohlen! ✅

---

## 🐛 Fehlerbehebung

### "python not found" in VS Code

1. Reload VS Code: `Ctrl+Shift+P` → "Reload Window"
2. Oder wähle Interpreter: `Ctrl+Shift+P` → "Python: Select Interpreter"
3. Wähle: `Python 3.13.7 64-bit ('.venv': venv)`

### "ModuleNotFoundError: PyQt5"

Das venv ist nicht aktiviert oder Pakete fehlen:

```bash
cd /home/smb/03_temp/04_Development/Python
source .venv/bin/activate
pip install PyQt5 matplotlib numpy astropy
```

---

## 📝 Zusammenfassung

| Frage | Antwort |
|-------|---------|
| Wo ist .venv? | `/home/smb/.../Python/.venv/` |
| Warum nicht in fits_viewer_app? | VS Code Workspace ist eine Ebene höher |
| Funktioniert es jetzt? | ✅ Ja! |
| Wie aktivieren aus fits_viewer_app? | `source activate_venv.sh` |
| Wie aktivieren aus Python? | `source .venv/bin/activate` |

---

**Das Virtual Environment ist korrekt konfiguriert und funktioniert in VS Code!** 🎉
