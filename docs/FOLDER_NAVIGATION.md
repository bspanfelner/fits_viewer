# FITS Viewer - Ordner-Navigation Feature

## 🆕 Neue Features (Version 1.1)

### 📂 Ordner öffnen

Sie können jetzt einen ganzen Ordner mit FITS-Dateien öffnen und zwischen den Dateien navigieren!

### Verwendung:

#### Methode 1: Menü
```
Datei → Ordner öffnen... (Ctrl+Shift+O)
```

#### Methode 2: Tastaturkürzel
```
Ctrl+Shift+O
```

### Navigation zwischen Dateien:

**Im Menü:**
- `Datei → Vorherige Datei` (←)
- `Datei → Nächste Datei` (→)

**Tastaturkürzel:**
- `←` oder `Left` = Vorherige Datei
- `→` oder `Right` = Nächste Datei

### Workflow-Beispiel:

1. **Ordner öffnen:**
   - Drücken Sie `Ctrl+Shift+O`
   - Wählen Sie einen Ordner mit FITS-Dateien
   - Die erste Datei wird automatisch geladen

2. **Durch Dateien navigieren:**
   - Drücken Sie `→` für die nächste Datei
   - Drücken Sie `←` für die vorherige Datei
   - Die Statusleiste zeigt: `Datei 3/15: galaxy_003.fits`

3. **Einzelne Datei öffnen:**
   - `Ctrl+O` öffnet wie gewohnt eine einzelne Datei
   - Die Ordner-Navigation bleibt aktiv wenn die Datei im gleichen Ordner ist

## 📋 Vollständige Tastaturkürzel

### Datei-Operationen
| Kürzel | Aktion |
|--------|--------|
| `Ctrl+O` | Datei öffnen |
| `Ctrl+Shift+O` | Ordner öffnen |
| `←` / `Left` | Vorherige Datei (im Ordner) |
| `→` / `Right` | Nächste Datei (im Ordner) |
| `Ctrl+Q` | Beenden |

### Ansicht
| Kürzel | Aktion |
|--------|--------|
| `Ctrl++` | Vergrößern |
| `Ctrl+-` | Verkleinern |
| `Ctrl+0` | Ansicht zurücksetzen |
| `Mausrad` | Zoom in/out |

### Hilfe
| Kürzel | Aktion |
|--------|--------|
| `F1` | Tastaturkürzel anzeigen |

## 🎯 Use Cases

### Use Case 1: Bildserien durchblättern
```
Wissenschaftler hat 50 Aufnahmen derselben Region:
1. Ordner öffnen (Ctrl+Shift+O)
2. Mit → durch alle Aufnahmen blättern
3. Schnell Qualität und Veränderungen prüfen
```

### Use Case 2: Vergleichen von Observationen
```
Mehrere FITS-Dateien aus verschiedenen Filtern:
1. Ordner öffnen
2. Mit ← → zwischen Filtern wechseln
3. Gleiche Colormap/Stretch für Vergleichbarkeit
```

### Use Case 3: Datenqualitätskontrolle
```
Batch von neuen Beobachtungen:
1. Ordner öffnen
2. Schnell durch alle Dateien navigieren
3. Schlechte Daten sofort identifizieren
```

## 🔍 Statusleiste-Informationen

Die Statusleiste zeigt jetzt:
- **Ohne Ordner:** `FITS Viewer - dateiname.fits`
- **Mit Ordner:** `Datei 5/20: galaxy_005.fits`
- **Beim Hover:** `X: 512, Y: 384, Value: 1234.56, RA: 12.3456°, Dec: -45.6789°`

## 💡 Tipps & Tricks

### Tipp 1: Schnelles Durchblättern
```
1. Öffnen Sie einen Ordner
2. Halten Sie → gedrückt
3. Sehen Sie alle Dateien im Schnelldurchlauf
```

### Tipp 2: Vergleich mit gleichen Einstellungen
```
1. Stellen Sie Colormap, Stretch, Interval ein
2. Navigieren Sie mit ← → durch Dateien
3. Einstellungen bleiben erhalten!
```

### Tipp 3: Kombiniert mit HDU-Navigation
```
- ← → navigiert zwischen DATEIEN
- HDU-Dropdown wechselt zwischen HDUs der AKTUELLEN Datei
```

## 🆚 Alt vs. Neu

### Vorher (Version 1.0):
```
❌ Nur einzelne Dateien öffnen
❌ Jede Datei manuell auswählen
❌ Umständlich bei vielen Dateien
```

### Jetzt (Version 1.1):
```
✅ Ganzen Ordner öffnen
✅ Mit Pfeiltasten durch Dateien
✅ Datei X/Y Anzeige in Statusleiste
✅ Menü-Einträge für Navigation
✅ Navigation-Buttons automatisch aktiviert/deaktiviert
```

## 📦 Menü-Struktur

```
Datei
├── Datei öffnen... (Ctrl+O)
├── Ordner öffnen... (Ctrl+Shift+O)
├── ───────────────────
├── ← Vorherige Datei (←)
├── Nächste Datei → (→)
├── ───────────────────
└── Beenden (Ctrl+Q)

Ansicht
├── Vergrößern (Ctrl++)
├── Verkleinern (Ctrl+-)
└── Ansicht zurücksetzen (Ctrl+0)

Hilfe
├── Über FITS Viewer
└── Tastaturkürzel (F1)
```

## 🐛 Bekannte Einschränkungen

1. **Sortierung:** Dateien werden alphabetisch sortiert
   - `galaxy_1.fits, galaxy_10.fits, galaxy_2.fits`
   - Tipp: Verwenden Sie führende Nullen: `galaxy_001.fits, galaxy_002.fits, ...`

2. **Unterordner:** Nur Dateien im gewählten Ordner (keine Rekursion)
   - Unterordner werden ignoriert

3. **Große Ordner:** Bei >1000 Dateien kann das Öffnen etwas dauern
   - Die Liste wird beim Ordner-Öffnen erstellt

## 🔄 Migration von Version 1.0

Keine Änderungen erforderlich! Die neue Version ist vollständig rückwärtskompatibel:
- ✅ Alte Kommandozeilen-Argumente funktionieren
- ✅ Einzelnes Datei-Öffnen wie gewohnt
- ✅ Alle bisherigen Features unverändert
- ✅ Neue Features sind optional

## 📝 Für Entwickler

### Neue Variablen:
```python
self.current_folder = None      # Aktuell geöffneter Ordner
self.folder_files = []          # Liste aller FITS-Dateien
self.current_file_index = -1    # Index der aktuellen Datei
```

### Neue Methoden:
```python
create_menu_bar()          # Erstellt Menüleiste
load_folder_dialog()       # Dialog für Ordner-Auswahl
load_folder()              # Lädt alle FITS aus Ordner
load_next_file()           # Nächste Datei
load_previous_file()       # Vorherige Datei
update_navigation_buttons()# Aktualisiert Button-Status
show_about()               # Über-Dialog
show_shortcuts()           # Tastaturkürzel-Hilfe
```

### Geänderte Methoden:
```python
load_fits_file()  # Aktualisiert jetzt auch folder_files Index
```

## 🚀 Kommandozeilen-Interface (unverändert)

```bash
# Einzelne Datei
python fits_viewer.py image.fits

# Oder Windows
FITSViewer.exe image.fits

# Ohne Argument (leeres Fenster)
python fits_viewer.py
```

---

**Viel Spaß beim Navigieren durch Ihre FITS-Daten! 🎉**
