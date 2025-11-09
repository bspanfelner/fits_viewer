# 🎯 FITS Viewer - Innovatives Navigations-Konzept
**Version 2.0 - Optimiert für alle Use Cases**

## 📋 Use Cases

### 1. **Doppelklick auf FITS-Datei** (Einzeldatei)
- Öffnet Datei direkt
- **NEU**: Prüft automatisch Ordner-Kontext
- Lädt alle FITS-Dateien aus gleichem Ordner
- → Sofortige Navigation möglich

### 2. **Datei öffnen (Ctrl+O)** (Einzeldatei aus Dialog)
- Datei-Dialog öffnet sich
- **NEU**: Lädt automatisch Ordner-Kontext mit
- → Nahtlose Navigation zu anderen Dateien

### 3. **Ordner öffnen (Ctrl+Shift+O)** (Mehrere Dateien)
- Ordner-Dialog öffnet sich
- Lädt alle FITS-Dateien
- Zeigt erste Datei
- → Volle Navigation verfügbar

---

## 🚀 Innovative Features

### 📁 **A) File Browser Panel** (Linke Seitenleiste)

```
┌─────────────────────────────┐
│ 📁 /path/to/fits/           │
│ ────────────────────────── │
│ 🔍 [Suche/Filter...]        │
│ ────────────────────────── │
│ 📊 [●] 42 Dateien           │
│ ────────────────────────── │
│                             │
│ ✓ galaxy_001.fits    [🖼]  │
│   galaxy_002.fits    [🖼]  │
│   galaxy_003.fits    [🖼]  │ ← Hover: Thumbnail Popup
│   nebula_m42.fits    [🖼]  │
│   star_field.fits    [🖼]  │
│                             │
│ ── Sortierung ──────────── │
│ ○ Name   ● Datum   ○ Größe │
│ ── Filter ─────────────── │
│ [x] .fits  [x] .fit  [ ] HDU│
└─────────────────────────────┘
```

**Features:**
- ✅ **Scrollbare Liste** aller FITS-Dateien
- ✅ **Thumbnail-Icons** (on hover: größere Vorschau)
- ✅ **Suchfeld** mit Live-Filter
- ✅ **Sortierung**: Name, Datum, Größe, Custom
- ✅ **Multi-Select**: Mehrere Dateien markieren
- ✅ **Checkmarks**: Aktuelle Datei markiert
- ✅ **Context-Menu**: Rechtsklick → Aktionen

---

### 🖼️ **B) Thumbnail Grid View** (F2 → Grid Mode)

```
┌────────────────────────────────────────────────────────┐
│  Thumbnail Ansicht (42 Dateien)          [Zurück] [⚙️] │
├────────────────────────────────────────────────────────┤
│  ┏━━━━━┓  ┏━━━━━┓  ┏━━━━━┓  ┏━━━━━┓  ┏━━━━━┓         │
│  ┃ 🌌  ┃  ┃ 🌌  ┃  ┃ 🌌  ┃  ┃ 🌌  ┃  ┃ 🌌  ┃         │
│  ┗━━━━━┛  ┗━━━━━┛  ┗━━━━━┛  ┗━━━━━┛  ┗━━━━━┛         │
│  gal_001  gal_002  gal_003  neb_042  star_01          │
│                                                         │
│  ┏━━━━━┓  ┏━━━━━┓  ┏━━━━━┓  ┏━━━━━┓  ┏━━━━━┓         │
│  ┃ 🌌  ┃  ┃ 🌌  ┃  ┃ 🌌  ┃  ┃ 🌌  ┃  ┃ 🌌  ┃         │
│  ┗━━━━━┛  ┗━━━━━┛  ┗━━━━━┛  ┗━━━━━┛  ┗━━━━━┛         │
│  ...                                                    │
└────────────────────────────────────────────────────────┘
```

**Features:**
- ✅ **Schnellübersicht** über alle Dateien
- ✅ **Klick auf Thumbnail** → Öffnet Datei
- ✅ **Hover** → Zeigt Details (Größe, Datum, Dimensionen)
- ✅ **Thumbnails cachen** für Performance
- ✅ **Grid-Größe anpassbar** (2x2 bis 10x10)
- ✅ **Lazy Loading** für große Ordner

---

### 🎬 **C) Smart Navigation Bar** (Unten)

```
┌────────────────────────────────────────────────────────┐
│                   Hauptansicht (Bild)                   │
└────────────────────────────────────────────────────────┘
┌────────────────────────────────────────────────────────┐
│ [◄◄] [◄] ▓▓▓▓▓▓▓▓▓░░░░░░░░░░░░░░ [►] [►►]           │
│  Datei 7/42: galaxy_007.fits                [⚙️] [📊] │
│                                                         │
│  ← ▓▓▓ Progress Bar (klickbar) ▓▓▓▓░░░░░░░░░ →       │
└────────────────────────────────────────────────────────┘
```

**Features:**
- ✅ **Progress Bar** mit klickbarer Position
- ✅ **[◄◄] First** | **[◄] Prev** | **[►] Next** | **[►►] Last**
- ✅ **Position-Label**: "Datei 7/42"
- ✅ **Dateiname** prominent angezeigt
- ✅ **Quick-Jump**: Klick auf Bar → Sprung zu Position

---

### ⚡ **D) Erweiterte Tastatur-Navigation**

| Taste | Funktion | Details |
|-------|----------|---------|
| **←** | Vorherige Datei | Wie bisher |
| **→** | Nächste Datei | Wie bisher |
| **Home** | Erste Datei | Sprung zum Anfang |
| **End** | Letzte Datei | Sprung zum Ende |
| **Page Up** | 10 Dateien zurück | Schnellsprung |
| **Page Down** | 10 Dateien vor | Schnellsprung |
| **Ctrl+G** | Gehe zu Datei # | Dialog: "Datei-Nummer eingeben" |
| **Ctrl+F** | Suche im Ordner | Öffnet File Browser Search |
| **F2** | Toggle Grid View | Zwischen Liste/Grid wechseln |
| **F3** | Nächstes Suchergebnis | Nach Ctrl+F |
| **F5** | Ordner neu laden | Refresh File List |
| **Space** | Play/Pause Slideshow | Siehe unten |
| **B** | Bookmark setzen | Markiert Datei |
| **Ctrl+B** | Bookmarks anzeigen | Liste aller Bookmarks |

---

### 🎥 **E) Slideshow Modus** (Space zum Starten)

```
┌────────────────────────────────────────────────────────┐
│                   🎬 SLIDESHOW MODE                     │
│                                                          │
│              [Bild wird hier angezeigt]                  │
│                                                          │
│  ────────────────────────────────────────────────────  │
│  ⏸️ Pause  |  ⏭️ Weiter  |  [■] Stop  |  ⚙️ 3s Intervall │
└────────────────────────────────────────────────────────┘
```

**Features:**
- ✅ **Auto-Play**: Wechselt automatisch zur nächsten Datei
- ✅ **Intervall einstellbar**: 1s - 30s
- ✅ **Space**: Play/Pause toggle
- ✅ **ESC**: Beendet Slideshow
- ✅ **Overlay-Controls** (ausblendbar)
- ✅ **Loop-Option**: Am Ende neu starten

---

### 🔖 **F) Bookmark-System**

```
┌─────────────────────────────┐
│ 🔖 Bookmarks (5)            │
├─────────────────────────────┤
│ ⭐ galaxy_042.fits          │
│ ⭐ nebula_m31.fits          │
│ ⭐ star_cluster.fits        │
│ ⭐ supernova.fits           │
│ ⭐ deep_field.fits          │
│                             │
│ [Alle entfernen]            │
└─────────────────────────────┘
```

**Features:**
- ✅ **Taste 'B'**: Setzt/Entfernt Bookmark
- ✅ **Ctrl+B**: Zeigt alle Bookmarks
- ✅ **Klick auf Bookmark**: Öffnet Datei
- ✅ **Persistent**: Gespeichert in .json
- ✅ **Export**: Bookmark-Liste exportieren

---

### 📚 **G) History & Zuletzt geöffnet**

```
┌─────────────────────────────┐
│ 📚 History (Letzte 20)      │
├─────────────────────────────┤
│ 1. galaxy_007.fits  (jetzt) │
│ 2. galaxy_005.fits          │
│ 3. nebula_042.fits          │
│ 4. star_field.fits          │
│ ...                         │
│                             │
│ [Zurück] [Vorwärts]         │
│ [History löschen]           │
└─────────────────────────────┘
```

**Features:**
- ✅ **Alt+←**: Zurück in History
- ✅ **Alt+→**: Vorwärts in History
- ✅ **History-Panel**: Zeigt letzte 20 Dateien
- ✅ **Persistent**: Zwischen Sitzungen gespeichert

---

### 🎯 **H) Intelligente Auto-Ordner-Erkennung**

**Beim Öffnen einer einzelnen Datei:**

```python
1. User öffnet: /data/fits/galaxy_007.fits
2. System prüft: Sind mehr FITS-Dateien im Ordner?
3. Ja → Dialog:
   
   ┌─────────────────────────────────────────┐
   │ 🔍 Weitere Dateien gefunden             │
   ├─────────────────────────────────────────┤
   │ Im Ordner wurden 42 weitere FITS-       │
   │ Dateien gefunden.                        │
   │                                          │
   │ [ ] Navigation aktivieren?               │
   │ [ ] Diesen Ordner automatisch laden     │
   │                                          │
   │ [Ja]  [Nein]  [Immer]  [Nie]           │
   └─────────────────────────────────────────┘

4. Bei "Ja": Volle Navigation verfügbar
5. Bei "Immer": Auto-Load in Einstellungen
```

---

### 🎨 **I) Visual Enhancements**

#### **1. Status-Overlay (ausblendbar)**
```
┌─────────────────────┐
│ 🎯 galaxy_007.fits  │
│ 📁 Datei 7/42       │
│ 📊 2048×2048        │
│ 💾 4.2 MB           │
└─────────────────────┘
```

#### **2. Thumbnail Preview on Hover**
```
File Browser:
  galaxy_003.fits  [🖼️] ← Hover
                    ↓
              ┌──────────┐
              │ Preview  │
              │ [Image]  │
              │ 2k×2k    │
              │ 3.8 MB   │
              └──────────┘
```

#### **3. Progress Indicator**
```
Beim Laden großer Ordner:
  ┌────────────────────────────┐
  │ Lade FITS-Dateien...       │
  │ ████████████░░░░░░░ 67%   │
  │ 28 von 42 geladen          │
  └────────────────────────────┘
```

---

## 🔧 Technische Implementierung

### **Architektur**

```python
class FileManager:
    """Verwaltet alle Datei-Operationen"""
    - load_folder()
    - get_file_list()
    - filter_files()
    - sort_files()
    
class ThumbnailCache:
    """Cached Thumbnails für Performance"""
    - generate_thumbnail()
    - get_cached()
    - clear_cache()
    
class NavigationManager:
    """Steuert Navigation-Logik"""
    - next_file()
    - prev_file()
    - jump_to_index()
    - jump_to_file()
    
class BookmarkManager:
    """Verwaltet Bookmarks"""
    - add_bookmark()
    - remove_bookmark()
    - load_bookmarks()
    - save_bookmarks()
    
class HistoryManager:
    """Verwaltet History"""
    - add_to_history()
    - get_history()
    - navigate_back()
    - navigate_forward()
```

### **UI-Komponenten**

```python
class FileBrowserPanel(QDockWidget):
    """Linke Seitenleiste mit Dateiliste"""
    
class ThumbnailGridView(QWidget):
    """Grid-Ansicht mit Thumbnails"""
    
class NavigationBar(QWidget):
    """Untere Navigationsleiste"""
    
class SlideshowDialog(QDialog):
    """Slideshow-Steuerung"""
```

---

## ⚙️ Einstellungen

```
┌────────────────────────────────┐
│ Einstellungen - Navigation      │
├────────────────────────────────┤
│ [x] Auto-Load Ordner-Kontext   │
│ [x] Thumbnail-Preview anzeigen │
│ [ ] Große Thumbnails (langsam) │
│                                 │
│ Slideshow Intervall: [3] Sek   │
│ History Größe: [20] Einträge   │
│                                 │
│ Thumbnail-Cache:                │
│   Größe: 150 MB / 500 MB       │
│   [Cache leeren]                │
│                                 │
│ [x] File Browser beim Start     │
│ [x] Navigation Bar anzeigen     │
│ [ ] Grid-View als Standard      │
└────────────────────────────────┘
```

---

## 📊 Vergleich: Vorher / Nachher

| Feature | v1.1 (Vorher) | v2.0 (Nachher) |
|---------|---------------|----------------|
| **Ordner-Navigation** | ✅ Pfeil-Tasten | ✅ + File Browser Panel |
| **Datei-Übersicht** | ❌ Keine | ✅ Grid View mit Thumbnails |
| **Suche** | ❌ Keine | ✅ Live-Search + Filter |
| **Bookmarks** | ❌ Keine | ✅ Vollständig |
| **History** | ❌ Keine | ✅ 20 Einträge |
| **Slideshow** | ❌ Keine | ✅ Auto-Play |
| **Thumbnails** | ❌ Keine | ✅ Cached Previews |
| **Sortierung** | ✅ Alphabetisch | ✅ + Datum, Größe |
| **Jump-to-File** | ❌ Keine | ✅ Ctrl+G |
| **Auto-Ordner** | ❌ Nein | ✅ Intelligente Erkennung |

---

## 🎬 User Flow Beispiele

### **Szenario 1: Astronom analysiert Beobachtungsnacht**

```
1. Ordner öffnen (Ctrl+Shift+O)
   → 150 FITS-Dateien geladen
   
2. Grid-View (F2)
   → Schnelle visuelle Übersicht
   
3. Interessante Objekte bookmarken (B)
   → 5 Bookmarks gesetzt
   
4. Zurück zu Detail-Ansicht
   → Analyse der Bookmarks
   
5. Slideshow (Space)
   → Alle Bookmarks im 5s-Intervall
```

### **Szenario 2: Schnelle Qualitätskontrolle**

```
1. Erste Datei öffnen
   → Auto-Load fragt nach Ordner-Kontext
   
2. Ja → 200 Dateien geladen
   
3. Schnell durchblättern (→→→)
   → Schlechte Bilder mit 'X' markieren
   
4. Filter: "Nicht markierte"
   → Nur gute Bilder bleiben
   
5. Export der Dateiliste
```

### **Szenario 3: Präsentation**

```
1. Bookmark-Kollektion vorbereiten
   → 10 beste Bilder markiert
   
2. Bookmarks öffnen (Ctrl+B)
   
3. Slideshow nur für Bookmarks
   → 10s Intervall, Loop aktiviert
   
4. Vollbild (F11)
   → Professionelle Präsentation
```

---

## 🚀 Prioritäten für Implementation

### **Phase 1: Basis (Must-Have)**
1. ✅ File Browser Panel (Linke Seite)
2. ✅ Enhanced Navigation Bar (Unten)
3. ✅ Erweiterte Tastatur-Shortcuts
4. ✅ Auto-Ordner-Erkennung

### **Phase 2: Komfort (Should-Have)**
5. ✅ Thumbnail Grid View
6. ✅ Suchfunktion + Filter
7. ✅ Sortier-Optionen
8. ✅ Progress Bar für Navigation

### **Phase 3: Power-Features (Nice-to-Have)**
9. ✅ Bookmark-System
10. ✅ History-Navigation
11. ✅ Slideshow-Modus
12. ✅ Thumbnail-Cache

---

## 💡 Innovative Ideen (Bonus)

### **1. Smart Jump (Ctrl+J)**
```
"Zeige alle Galaxien"
→ KI-Filter basierend auf Dateiname
→ galaxy_*, gal_*, ngc_*
```

### **2. Compare Mode (Ctrl+D)**
```
Split-Screen: Zwei Dateien nebeneinander
→ Blink-Compare für Veränderungen
```

### **3. Statistics Dashboard (F9)**
```
Übersicht über gesamten Ordner:
- Durchschnittliche Größe
- Helligkeitsverteilung
- Zeitstempel-Timeline
```

### **4. Drag & Drop Reordering**
```
File Browser: Dateien per Drag & Drop
→ Custom Sort-Order
→ Speichert Reihenfolge
```

---

## 📝 Zusammenfassung

**Das neue Konzept bietet:**

✅ **3 Wege zu navigieren**: Tastatur, File Browser, Grid View  
✅ **Alle Use Cases abgedeckt**: Einzeldatei, Dialog, Ordner  
✅ **Intelligente Auto-Erkennung**: Kontext wird automatisch geladen  
✅ **Power-User Features**: Bookmarks, History, Slideshow  
✅ **Performance**: Thumbnail-Cache, Lazy Loading  
✅ **Intuitive UX**: Klare Struktur, visuelle Feedback  

**Ergebnis: Ein professioneller FITS-Viewer auf wissenschaftlichem Niveau! 🚀**
