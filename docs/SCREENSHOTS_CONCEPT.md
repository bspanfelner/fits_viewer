# FITS Viewer v2.0 - UI Screenshots (Konzept)

## 🖼️ Hauptfenster v2.0

```
┌──────────────────────────────────────────────────────────────────────────────┐
│ FITS Viewer v2.0 - Datei 7/42: galaxy_007.fits                              │
├──────────────────────────────────────────────────────────────────────────────┤
│ Datei | Ansicht | Hilfe                                                      │
├────────┬─────────────────────────────────────────────────┬──────────────────┤
│        │ [Load FITS File] HDU: [0 ▼] Colormap: [gray ▼] │                  │
│ 📁 FILE│ Stretch: [Sqrt ▼] Interval: [ZScale ▼] [✓] Auto│  Header          │
│ BROWSER│ ┌───────────────────────────────────────────────┐│ ┌──────────────┐│
│        │ │                                               ││ │SIMPLE  = T   ││
│ 🔍 [   ]│ │                                               ││ │BITPIX  = -32 ││
│ 42 Dat.│ │                                               ││ │NAXIS   = 2   ││
│ ─────  │ │          🌌 FITS Image Display               ││ │NAXIS1  = 2048││
│● Name  │ │                                               ││ │NAXIS2  = 2048││
│○ Datum │ │                                               ││ │OBJECT  = M31 ││
│○ Größe │ │                                               ││ │              ││
│ ─────  │ │                                               ││ └──────────────┘│
│✓gal007 │ │                                               ││                  │
│📄gal008│ │                                               ││  Statistics      │
│📄neb042│ └───────────────────────────────────────────────┘│ ┌──────────────┐│
│📄star01│ ┌───────────────────────────────────────────────┐│ │Shape: 2048×  ││
│  ...   │ │ ████████████████░░░░░░░░░░░░░░░░░░░░ Progress││ │      2048    ││
│        │ │ 📁 7/42: galaxy_007.fits                      ││ │Min: 0.123    ││
│[⏮◄►⏭] │ └───────────────────────────────────────────────┘│ │Max: 1234.56  ││
│ 7/42   │ [Zoom In] [Zoom Out] [Reset View]               │ │Mean: 98.7    ││
│[Jump..]│                                                   │ └──────────────┘│
└────────┴───────────────────────────────────────────────────┴──────────────────┤
│ Status: ✅ Ordner geladen: 42 FITS-Dateien | Navigation: ← → | Hilfe: F1     │
└──────────────────────────────────────────────────────────────────────────────┘
```

**Bildschirm-Aufteilung:**
- Links (300px): File Browser Panel
- Mitte (900px): Viewer mit Bild & Navigation Bar
- Rechts (400px): Info-Tabs (Header, Statistics, Tools)

---

## 📁 File Browser Detail

```
┌─────────────────────────────────┐
│ 📁 File Browser          [🔄]  │
│ /data/observations/2025-11-09/  │
│ ───────────────────────────────│
│ 🔍 [galaxy...              ]   │ ← Suchfeld (Ctrl+F)
│ 23 von 150 Dateien (gefiltert) │
│ ───────────────────────────────│
│ Sortierung                      │
│ ○ Name  ● Datum  ○ Größe       │ ← Radio-Buttons
│ ───────────────────────────────│
│                                 │
│ ✓ galaxy_001.fits              │ ← Fett = Aktuell
│ 📄 galaxy_007.fits              │ ← Normal = Nicht geladen
│ 📄 galaxy_015.fits              │
│ 📄 galaxy_023.fits              │
│ 📄 galaxy_031.fits              │ ← Scrollbar →
│ 📄 galaxy_042.fits              │
│ 📄 galaxy_055.fits              │
│ 📄 galaxy_063.fits              │
│ ...                             │
│                                 │
│ ───────────────────────────────│
│ [⏮] [◄] 7/23 [►] [⏭]         │ ← Quick-Nav Buttons
│ ───────────────────────────────│
│ [Springe zu Datei... (Ctrl+G)] │
└─────────────────────────────────┘
```

**Features sichtbar:**
- Ordner-Pfad oben (grau)
- Reload-Button (🔄)
- Suchfeld mit Icon (🔍)
- Datei-Counter mit Filter-Info
- Radio-Buttons für Sortierung
- Liste mit Icons (✓ = aktiv, 📄 = normal)
- Navigation Buttons unten
- Jump-to-File Button

---

## 📊 Navigation Bar Detail

```
┌────────────────────────────────────────────────┐
│ ████████████████████░░░░░░░░░░░░░░░░░░░░░░░ │ ← Klickbar!
│ 📁 7/42: galaxy_007.fits                       │
└────────────────────────────────────────────────┘
```

**Interaktiv:**
- Progress Bar zeigt 40% gefüllt (Datei 7 von 42 ≈ 16.6%)
- Klick auf 50% → Springt zu Datei ~21
- Klick auf 90% → Springt zu Datei ~38

**Hover-Effekt:** (gedacht)
```
Mauszeiger über Bar:
┌────────────────────────────────────────────────┐
│ ████████↓███░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │
│        Datei ~17                               │
└────────────────────────────────────────────────┘
```

---

## 🔍 Suche aktiv

```
┌─────────────────────────────────┐
│ 📁 File Browser          [🔄]  │
│ /data/observations/             │
│ ───────────────────────────────│
│ 🔍 [m31              ] [×]     │ ← Suche aktiv
│ 5 von 150 Dateien (gefiltert)  │ ← Filter-Info
│ ───────────────────────────────│
│ ○ Name  ● Datum  ○ Größe       │
│ ───────────────────────────────│
│                                 │
│ ✓ andromeda_m31.fits           │ ← Nur Treffer
│ 📄 galaxy_m31_001.fits          │
│ 📄 galaxy_m31_002.fits          │
│ 📄 m31_deep.fits                │
│ 📄 ngc224_m31.fits              │
│                                 │
│ (5 Treffer für "m31")           │
│                                 │
│ ───────────────────────────────│
│ [⏮] [◄] 1/5 [►] [⏭]           │
└─────────────────────────────────┘
```

**Effekt:**
- Nur matchende Dateien sichtbar
- Counter zeigt "5 von 150 (gefiltert)"
- Navigation funktioniert nur durch Treffer
- [×] Button zum Löschen der Suche

---

## 💬 Auto-Ordner-Dialog

```
┌─────────────────────────────────────────┐
│ 🔍 Weitere FITS-Dateien gefunden        │
├─────────────────────────────────────────┤
│                                          │
│ Im Ordner wurden 42 FITS-Dateien        │
│ gefunden.                                │
│                                          │
│ Möchten Sie den Ordner-Kontext laden?   │
│                                          │
│ Dadurch wird Navigation zwischen den     │
│ Dateien möglich (← → Tasten).           │
│                                          │
│ ┌──────────────────────────────────────┐│
│ │ ℹ️ Tipp: Sie können jederzeit mit    ││
│ │ Ctrl+Shift+O weitere Ordner öffnen.  ││
│ └──────────────────────────────────────┘│
│                                          │
│   [Ja, laden]  [Nein, nur diese Datei]  │
└─────────────────────────────────────────┘
```

**Erscheint wenn:**
- Einzelne Datei per Ctrl+O geöffnet
- Oder: Doppelklick auf .fits Datei
- UND: Mindestens 2 FITS-Dateien im gleichen Ordner

---

## 🎯 Jump-to-File Dialog

```
┌─────────────────────────────────────────┐
│ Springe zu Datei                        │
├─────────────────────────────────────────┤
│                                          │
│ Datei-Nummer (1-42):                    │
│                                          │
│ ┌──────────────────────────────────────┐│
│ │ [25                                ] ││
│ └──────────────────────────────────────┘│
│                                          │
│ ℹ️ Aktuelle Position: 7/42              │
│                                          │
│         [OK]         [Abbrechen]         │
└─────────────────────────────────────────┘
```

**Triggered by:** Ctrl+G

**Validierung:**
- Nur Zahlen erlaubt
- Range: 1 bis Anzahl Dateien
- Enter = OK
- Escape = Abbrechen

---

## 📋 Tastaturkürzel Dialog (F1)

```
┌──────────────────────────────────────────────────────────┐
│ Tastaturkürzel - FITS Viewer v2.0                        │
├──────────────────────────────────────────────────────────┤
│                                                            │
│ 📁 Datei-Operationen:                                     │
│ ┌────────────────┬─────────────────────────────────────┐│
│ │ Ctrl+O         │ Datei öffnen (mit Auto-Erkennung)  ││
│ │ Ctrl+Shift+O   │ Ordner öffnen                       ││
│ │ Ctrl+Q         │ Beenden                             ││
│ │ F5             │ Ordner neu laden                    ││
│ └────────────────┴─────────────────────────────────────┘│
│                                                            │
│ ⚡ Navigation:                                            │
│ ┌────────────────┬─────────────────────────────────────┐│
│ │ ← / →          │ Vorherige/Nächste Datei             ││
│ │ Home / End     │ Erste/Letzte Datei                  ││
│ │ Page Up/Down   │ ±10 Dateien                         ││
│ │ Ctrl+G         │ Springe zu Datei...                 ││
│ │ Ctrl+F         │ Suche fokussieren                   ││
│ └────────────────┴─────────────────────────────────────┘│
│                                                            │
│ 🔎 Ansicht:                                               │
│ ┌────────────────┬─────────────────────────────────────┐│
│ │ Ctrl++         │ Vergrößern                          ││
│ │ Ctrl+-         │ Verkleinern                         ││
│ │ Ctrl+0         │ Reset                               ││
│ │ Mausrad        │ Zoom                                ││
│ └────────────────┴─────────────────────────────────────┘│
│                                                            │
│ [Weitere Infos...]                     [OK]               │
└──────────────────────────────────────────────────────────┘
```

**Scrollbar auf der rechten Seite für längere Liste.**

---

## 🎨 Sortierung Visualisierung

### Name (Alphabetisch)
```
● Name  ○ Datum  ○ Größe

📄 andromeda_m31.fits
📄 galaxy_001.fits
📄 galaxy_002.fits
✓ galaxy_007.fits
📄 nebula_m42.fits
📄 star_field.fits
```

### Datum (Neueste zuerst)
```
○ Name  ● Datum  ○ Größe

✓ galaxy_007.fits      (heute, 14:30)
📄 nebula_m42.fits      (heute, 10:15)
📄 andromeda_m31.fits   (gestern)
📄 star_field.fits      (2 Tage alt)
📄 galaxy_001.fits      (1 Woche alt)
📄 galaxy_002.fits      (1 Woche alt)
```

### Größe (Größte zuerst)
```
○ Name  ○ Datum  ● Größe

📄 nebula_m42.fits      (8.5 MB)
✓ galaxy_007.fits      (4.2 MB)
📄 andromeda_m31.fits   (3.8 MB)
📄 star_field.fits      (2.1 MB)
📄 galaxy_001.fits      (1.9 MB)
📄 galaxy_002.fits      (1.8 MB)
```

---

## 📐 Window Sizes

### Minimum
```
1400×800 Pixel
- File Browser: 250px
- Viewer: 700px
- Info Panel: 350px
```

### Empfohlen
```
1600×900 Pixel (Standard)
- File Browser: 300px
- Viewer: 900px
- Info Panel: 400px
```

### Large Display
```
1920×1080 oder größer
- File Browser: 400px (Max)
- Viewer: 1100px+
- Info Panel: 400px
```

---

## 🎨 Color Scheme

### File Browser
- Background: #FFFFFF (Weiß)
- Aktuelle Datei: #C8E6FF (Hellblau)
- Hover: #E8F4FF (Sehr Hellblau)
- Border: #CCCCCC (Grau)

### Progress Bar
- Filled: #4CAF50 (Grün)
- Empty: #F0F0F0 (Hellgrau)
- Border: #CCCCCC (Grau)

### Text
- Normal: #000000 (Schwarz)
- Grayed: #666666 (Dunkelgrau)
- Info: #999999 (Hellgrau)

---

## 📸 Screenshot-Checkliste

Wenn echte Screenshots erstellt werden:

✅ **File Browser**
- [ ] Liste mit 10+ Dateien
- [ ] Eine Datei als "aktuell" markiert (✓ + fett)
- [ ] Suchfeld leer
- [ ] Radio-Buttons sichtbar
- [ ] Navigation Buttons sichtbar

✅ **Main Viewer**
- [ ] FITS-Bild geladen (Galaxie/Nebel)
- [ ] Controls oben (HDU, Colormap, etc.)
- [ ] Navigation Bar unten mit Progress
- [ ] Zoom Buttons sichtbar

✅ **Info Panel**
- [ ] Header-Tab mit FITS-Header
- [ ] Statistics-Tab mit Zahlen
- [ ] Histogram sichtbar

✅ **Dialogs**
- [ ] Auto-Ordner-Dialog
- [ ] Jump-to-File Dialog
- [ ] Tastaturkürzel Dialog

✅ **Suche Demo**
- [ ] Suchfeld mit Text
- [ ] Gefilterte Liste
- [ ] Counter zeigt "X von Y (gefiltert)"

---

**Notiz:** Diese ASCII-Art-Screenshots dienen als Konzept. 
Echte Screenshots sollten mit einem Theme erstellt werden, das gut aussieht.
