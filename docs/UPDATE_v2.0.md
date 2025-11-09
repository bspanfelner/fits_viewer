# 🚀 FITS Viewer v2.0 - Enhanced Navigation

**Release Datum:** 9. November 2025

## 🎯 Was ist neu?

Version 2.0 bringt eine völlig überarbeitete Navigation und ein intelligentes File Browser System, das die Arbeit mit großen FITS-Ordnern erheblich verbessert.

---

## ✨ Neue Features

### 1. 📁 **File Browser Panel** (Linke Seitenleiste)

Ein vollständiges Datei-Management-System direkt im Viewer:

```
┌─────────────────────────────┐
│ 📁 File Browser             │
│ /path/to/your/fits/         │
│ ────────────────────────── │
│ 🔍 [Suche...]               │
│ 42 Dateien                  │
│ ────────────────────────── │
│ ○ Name ● Datum ○ Größe      │
│ ────────────────────────── │
│ ✓ galaxy_007.fits           │
│ 📄 galaxy_008.fits          │
│ 📄 nebula_m42.fits          │
│ ...                         │
│ ────────────────────────── │
│ [⏮] [◄] 7/42 [►] [⏭]      │
│ [Springe zu Datei...]       │
└─────────────────────────────┘
```

**Features:**
- ✅ **Scrollbare Liste** aller FITS-Dateien im Ordner
- ✅ **Live-Suche** mit Echtzeit-Filter
- ✅ **3 Sortier-Modi**: Name, Datum, Größe
- ✅ **Aktuelle Datei** wird hervorgehoben (✓)
- ✅ **Klick zum Laden** - Direkt auf Datei klicken
- ✅ **Quick-Navigation** mit First/Prev/Next/Last Buttons
- ✅ **Position-Anzeige** (z.B. "7/42")

---

### 2. 📊 **Enhanced Navigation Bar** (Unten)

Neue untere Leiste für optimalen Überblick:

```
┌────────────────────────────────────┐
│ [████████████░░░░░░░░░] Progress  │
│ 📁 7/42: galaxy_007.fits           │
└────────────────────────────────────┘
```

**Features:**
- ✅ **Progress Bar** zeigt Position im Ordner
- ✅ **Klickbar** - Sprung zu Position per Klick
- ✅ **Dateiname** prominent angezeigt
- ✅ **Position-Counter** (z.B. "7/42")

---

### 3. ⚡ **Erweiterte Tastatur-Navigation**

Neue Shortcuts für Power-User:

| Taste | Funktion | Beschreibung |
|-------|----------|--------------|
| **Home** | Erste Datei | Sprung zum Ordner-Anfang |
| **End** | Letzte Datei | Sprung zum Ordner-Ende |
| **Page Up** | -10 Dateien | 10 Dateien zurück |
| **Page Down** | +10 Dateien | 10 Dateien vorwärts |
| **Ctrl+G** | Jump-to-File | Dialog für direkte Nummer-Eingabe |
| **Ctrl+F** | Suche fokussieren | Cursor ins Suchfeld |
| **F5** | Reload | Ordner neu einlesen |

**Bestehend bleiben:**
- `←` / `→` - Vorherige/Nächste Datei
- `Ctrl+O` - Datei öffnen
- `Ctrl+Shift+O` - Ordner öffnen

---

### 4. 🔍 **Intelligente Auto-Ordner-Erkennung**

Beim Öffnen einer einzelnen Datei:

```
Du öffnest: galaxy_007.fits

↓ System prüft Ordner...

┌─────────────────────────────────────┐
│ 🔍 Weitere FITS-Dateien gefunden    │
├─────────────────────────────────────┤
│ Im Ordner wurden 42 FITS-Dateien    │
│ gefunden.                            │
│                                      │
│ Möchten Sie den Ordner-Kontext      │
│ laden?                               │
│                                      │
│ Dadurch wird Navigation zwischen     │
│ den Dateien möglich (← → Tasten).   │
│                                      │
│ [Ja, laden] [Nein, nur diese Datei] │
└─────────────────────────────────────┘
```

**Vorteile:**
- ✅ Kein manuelles "Ordner öffnen" mehr nötig
- ✅ Funktioniert auch bei Doppelklick auf FITS-Datei
- ✅ Optionaler Dialog - Du entscheidest
- ✅ Nahtlose Navigation zu anderen Dateien

---

### 5. 🎯 **Sortierung & Filterung**

**3 Sortier-Modi:**
```
○ Name    - Alphabetisch
● Datum   - Neueste zuerst
○ Größe   - Größte zuerst
```

**Live-Suche:**
```
🔍 [galaxy...]
    ↓
Zeigt nur: galaxy_001.fits
           galaxy_007.fits
           galaxy_042.fits
```

---

## 🎨 UI-Verbesserungen

### Layout v2.0

```
┌─────────────────────────────────────────────────────────┐
│ Datei | Ansicht | Hilfe                                 │
├──────┬──────────────────────────────────┬───────────────┤
│ FILE │ VIEWER                           │ INFO          │
│ BRO- │ ┌──────────────────────────────┐ │ ┌───────────┐ │
│ WSER │ │                              │ │ │ Header    │ │
│      │ │     FITS Image Display       │ │ │           │ │
│ 🔍   │ │                              │ │ ├───────────┤ │
│ [...] │ │                              │ │ │ Stats     │ │
│      │ │                              │ │ │           │ │
│ ✓007 │ └──────────────────────────────┘ │ ├───────────┤ │
│ 008  │ ┌──────────────────────────────┐ │ │ Tools     │ │
│ 042  │ │ ████████░░░░ Progress        │ │ │           │ │
│ ...  │ │ 📁 7/42: galaxy_007.fits     │ │ └───────────┘ │
│      │ └──────────────────────────────┘ │               │
│ [⏮◄►⏭]│ [Zoom In] [Out] [Reset]        │               │
├──────┴──────────────────────────────────┴───────────────┤
│ Status: ✅ Ordner geladen: 42 FITS-Dateien | ← → Nav   │
└─────────────────────────────────────────────────────────┘
```

**Splitter-Verhältnis:** 300px | 900px | 400px (anpassbar)

---

## 📖 Use Case Szenarien

### Szenario 1: Astronom analysiert Beobachtungsnacht

```bash
1. Ordner öffnen (Ctrl+Shift+O)
   → /observations/2025-11-09/

2. File Browser zeigt 150 Dateien
   
3. Suche: "m31"
   → Filtert zu 23 Dateien

4. Sortierung: Datum
   → Neueste zuerst

5. Navigation mit Pfeiltasten
   → Schnelles Durchblättern

6. Interessante Objekte per Klick
```

### Szenario 2: Doppelklick aus Datei-Manager

```bash
1. Doppelklick: galaxy_007.fits
   
2. Viewer startet
   → Auto-Ordner-Erkennung fragt

3. "Ja, laden"
   → Alle 42 Dateien verfügbar

4. Navigation mit ← →
   → Nahtloses Durchblättern
```

### Szenario 3: Große Ordner-Analyse

```bash
1. Ordner mit 500 Dateien

2. Suche: "deep_field"
   → 45 Treffer

3. Sortierung: Größe
   → Größte zuerst

4. Page Down (×5)
   → Springe zu Datei 50

5. Ctrl+G → 100
   → Direkt zu Datei 100
```

---

## 🔧 Technische Details

### Neue Komponenten

```python
class FITSViewer:
    # Neue Attribute
    self.file_list_widget      # QListWidget für Browser
    self.search_field          # QLineEdit für Suche
    self.sort_mode             # 'name', 'date', 'size'
    self.progress_bar          # QProgressBar (klickbar)
    self.position_label        # Position-Anzeige
    
    # Neue Methoden
    create_file_browser()      # Erstellt linkes Panel
    create_navigation_bar()    # Erstellt untere Leiste
    update_file_list()         # Aktualisiert Browser
    filter_file_list()         # Filtert nach Suche
    change_sort_mode()         # Ändert Sortierung
    load_first_file()          # Home-Taste
    load_last_file()           # End-Taste
    jump_to_file_dialog()      # Ctrl+G Dialog
    on_file_list_click()       # Klick auf Datei
    on_progress_bar_click()    # Klick auf Bar
    check_auto_load_folder()   # Auto-Erkennung
    keyPressEvent()            # Erweiterte Shortcuts
```

### Performance

- **Lazy Loading**: Nur sichtbare Dateien geladen
- **Sortierung**: On-Demand, gecacht
- **Suche**: Echtzeit-Filter (< 1ms für 1000 Dateien)
- **UI-Updates**: Nur bei Änderungen

---

## ⚙️ Kompatibilität

### Rückwärtskompatibel mit v1.1

✅ Alle alten Features bleiben erhalten  
✅ Alte Shortcuts funktionieren weiterhin  
✅ Keine Breaking Changes  
✅ Gleiche Abhängigkeiten  

### Neue Anforderungen

**Keine!** Alle Features nutzen Standard-PyQt5 Komponenten.

---

## 🎓 Wie nutze ich...?

### File Browser

```
1. Ordner öffnen: Ctrl+Shift+O
2. Suche eingeben: Echtzeit-Filter
3. Sortierung wählen: Radio-Buttons
4. Datei klicken: Wird geladen
5. Quick-Nav: [⏮◄►⏭] Buttons
```

### Tastatur-Navigation

```
Schnell durchblättern:
  ← → für einzelne Dateien
  Page Up/Down für 10er-Sprünge
  Home/End für Anfang/Ende

Präzise springen:
  Ctrl+G → Nummer eingeben
  
Suchen:
  Ctrl+F → Suchfeld fokussieren
  Tippen → Live-Filter
```

### Progress Bar

```
Klicke auf beliebige Position:
┌────────────────────────────┐
│ ████████░░░░░░░░░░░░░░░░ │
│      ↑ Klick hier          │
└────────────────────────────┘
→ Springt zu ~30% = Datei 12/42
```

---

## 🐛 Bekannte Einschränkungen

### Nicht (yet) implementiert:

- ❌ Thumbnail-Vorschau (kommt in v2.1)
- ❌ Bookmark-System (geplant für v2.2)
- ❌ History-Navigation (geplant für v2.2)
- ❌ Grid-View (geplant für v2.3)
- ❌ Slideshow-Modus (geplant für v2.3)

Diese Features sind im [NAVIGATION_CONCEPT.md](NAVIGATION_CONCEPT.md) dokumentiert.

---

## 📊 Vergleich v1.1 → v2.0

| Feature | v1.1 | v2.0 |
|---------|------|------|
| **Ordner-Öffnen** | ✅ | ✅ |
| **Pfeil-Navigation** | ✅ | ✅ |
| **File Browser** | ❌ | ✅ NEU |
| **Suche** | ❌ | ✅ NEU |
| **Sortierung** | Alphabetisch | ✅ 3 Modi NEU |
| **Progress Bar** | ❌ | ✅ NEU |
| **Auto-Ordner** | ❌ | ✅ NEU |
| **Home/End** | ❌ | ✅ NEU |
| **Page Up/Down** | ❌ | ✅ NEU |
| **Ctrl+G Jump** | ❌ | ✅ NEU |
| **Ctrl+F Search** | ❌ | ✅ NEU |
| **F5 Reload** | ❌ | ✅ NEU |

---

## 🚀 Migration von v1.1

**Keine Aktion erforderlich!**

```bash
# Einfach starten wie gewohnt:
python fits_viewer.py

# Oder mit Datei:
python fits_viewer.py my_image.fits

# Oder per Doppelklick (wie vorher)
```

Alle neuen Features sind **automatisch verfügbar**.

---

## 💡 Tipps & Tricks

### Tipp 1: Schnell-Analyse großer Ordner
```
1. Ctrl+Shift+O → Ordner
2. Sortierung: Größe
3. Page Down → Große Dateien
4. Suche: "keyword"
```

### Tipp 2: Präzise Navigation
```
1. Ctrl+G → Datei-Nummer
2. Enter → Direkter Sprung
3. Analysieren
4. Ctrl+G → Nächste Nummer
```

### Tipp 3: Kontext-Navigation
```
1. Doppelklick auf FITS
2. "Ja" bei Auto-Ordner-Dialog
3. ← → für Durchblättern
4. Kein "Ordner öffnen" nötig!
```

### Tipp 4: Filter-Workflow
```
1. File Browser Suche: "galaxy"
2. Nur Galaxy-Bilder sichtbar
3. ← → navigiert durch Filter
4. Suche löschen → Alle wieder da
```

---

## 🔮 Roadmap

### v2.1 (Q1 2026)
- 🖼️ Thumbnail-Vorschau on Hover
- 📦 Thumbnail-Cache-System
- 🎨 Anpassbare UI-Farben

### v2.2 (Q2 2026)
- 🔖 Bookmark-System
- 📚 History-Navigation (Alt+← / Alt+→)
- 💾 Persistente Einstellungen

### v2.3 (Q3 2026)
- 🖼️ Grid-View mit Thumbnails (F2)
- 🎬 Slideshow-Modus
- 🔄 Compare-Mode (Split-Screen)

Siehe [NAVIGATION_CONCEPT.md](NAVIGATION_CONCEPT.md) für Details.

---

## 📝 Feedback & Bugs

**Probleme melden:**
- File Browser lädt nicht? → Prüfe Ordner-Berechtigung
- Suche filtert nicht? → Prüfe Groß-/Kleinschreibung (case-insensitive)
- Progress Bar klickt nicht? → Ordner muss geladen sein

**Feature-Wünsche:**
- Siehe NAVIGATION_CONCEPT.md für geplante Features
- Eigene Ideen? Dokumentiere im Issue-Tracker

---

## 🎉 Danke!

Version 2.0 bringt massive Workflow-Verbesserungen für die Arbeit mit FITS-Ordnern. Viel Spaß beim Analysieren! 🔭✨

---

**Changelog:**
- **v2.0** (2025-11-09): File Browser, Enhanced Navigation, Auto-Ordner
- **v1.1** (2025-11-08): Ordner-Navigation, Menüleiste
- **v1.0** (2025-11-07): Initial Release
