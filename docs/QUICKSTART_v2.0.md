# 🚀 Quick Start - FITS Viewer v2.0

## Neu in v2.0? In 60 Sekunden startklar!

### 📁 **1. File Browser nutzen**

```
Linke Seite = Dein neuer bester Freund!

┌─────────────────────┐
│ 📁 File Browser     │  ← Hier sind alle Dateien
│ ────────────────── │
│ 🔍 [Suche...]       │  ← Echtzeit-Filter
│ ────────────────── │
│ ✓ galaxy_007.fits   │  ← Aktuelle Datei (fett)
│ 📄 galaxy_008.fits  │  ← Klick = Laden
│ 📄 nebula_m42.fits  │
└─────────────────────┘
```

**Aktion:** Klicke auf beliebige Datei → Wird geladen!

---

### ⚡ **2. Schnell-Navigation**

**Drei Wege zum Navigieren:**

#### A) Tastatur (Schnellste!)
```
←  →       = Einzelne Dateien
Home / End = Erste / Letzte
Page ↑ ↓   = 10er-Sprünge
Ctrl+G     = Springe zu Nummer...
```

#### B) File Browser Buttons
```
[⏮] [◄] 7/42 [►] [⏭]
  ↑   ↑    ↑   ↑   ↑
First Prev Pos Next Last
```

#### C) Progress Bar (Unten)
```
████████░░░░░░░░ ← Klick auf Position = Sprung!
```

---

### 🔍 **3. Suche & Filter**

**Im File Browser Suchfeld tippen:**

```
🔍 [galaxy...]
    ↓
Zeigt nur:
  ✓ galaxy_001.fits
  📄 galaxy_007.fits
  📄 galaxy_042.fits

Löschen → Alles wieder da
```

**Tipp:** `Ctrl+F` = Direkt ins Suchfeld springen

---

### 📊 **4. Sortierung**

**Radio-Buttons im File Browser:**

```
● Name   - Alphabetisch (Standard)
○ Datum  - Neueste zuerst
○ Größe  - Größte zuerst
```

Klicken = Sofort umsortiert!

---

### 🎯 **5. Auto-Ordner-Erkennung**

**Szenario:** Du öffnest eine einzelne Datei (z.B. per Doppelklick)

```
1. Datei wird geladen
   
2. Dialog erscheint:
   ┌─────────────────────────────┐
   │ 🔍 42 weitere Dateien       │
   │ gefunden!                    │
   │                              │
   │ Ordner-Kontext laden?        │
   │                              │
   │ [Ja, laden] [Nein]          │
   └─────────────────────────────┘

3. "Ja" klicken
   
4. ← → funktioniert sofort!
```

**Ergebnis:** Nahtlose Navigation, ohne manuell Ordner öffnen zu müssen.

---

## 🎓 Häufige Workflows

### Workflow 1: Ordner durchblättern (Basic)

```bash
1. Ctrl+Shift+O
2. Ordner wählen
3. ← → zum Durchblättern
```

### Workflow 2: Gezielte Suche (Intermediate)

```bash
1. Ctrl+Shift+O → Ordner
2. Ctrl+F → Suche fokussieren
3. "m31" tippen
4. ← → durch Ergebnisse
5. Suche löschen → Reset
```

### Workflow 3: Große Ordner-Analyse (Advanced)

```bash
1. Ctrl+Shift+O → 500 Dateien
2. Sortierung: Größe
3. Page Down (×3) → Datei 30
4. ← → zum Fine-Tunen
5. Ctrl+G → 100 → Sprung
6. Suche: "deep" → Filter
7. ← → durch Filter
```

---

## 💡 Pro-Tipps

### Tipp 1: Progress Bar als Übersicht
```
Klick auf 25% der Bar = Springe zu Datei ~10/42
Klick auf 75% der Bar = Springe zu Datei ~30/42
```

### Tipp 2: Suche kombiniert mit Sortierung
```
1. Suche: "galaxy"
2. Sortierung: Datum
   → Neueste Galaxy-Bilder zuerst!
```

### Tipp 3: Position-Label im File Browser
```
7/42 ← Zeigt Position
      Auch bei gefilterter Liste!
```

### Tipp 4: F5 zum Reload
```
Neue Dateien im Ordner?
→ F5 drücken
→ Liste wird aktualisiert
```

---

## 🎯 Cheat Sheet

| Was du tun willst | Wie es geht |
|-------------------|-------------|
| **Ordner öffnen** | `Ctrl+Shift+O` |
| **Datei öffnen** | `Ctrl+O` |
| **Nächste Datei** | `→` oder File Browser Klick |
| **Vorherige** | `←` |
| **Erste** | `Home` oder [⏮] |
| **Letzte** | `End` oder [⏭] |
| **+10 vorwärts** | `Page Down` |
| **-10 rückwärts** | `Page Up` |
| **Zu Nummer X** | `Ctrl+G` → Nummer |
| **Suchen** | `Ctrl+F` → Suchfeld |
| **Sortieren** | Radio-Buttons klicken |
| **Reload** | `F5` |
| **Zoom** | `Mausrad` oder `Ctrl +/-` |
| **Hilfe** | `F1` |

---

## ❓ FAQ

### **Q: File Browser zeigt keine Dateien?**
**A:** Ordner muss zuerst geladen werden (`Ctrl+Shift+O`)

### **Q: Suche findet nichts?**
**A:** Suche ist case-insensitive. Prüfe Tippfehler.

### **Q: Progress Bar reagiert nicht?**
**A:** Ordner muss geladen sein. Klick nur bei ≥2 Dateien.

### **Q: Auto-Ordner-Dialog nervt?**
**A:** Einmal "Nein" → Lädt nur Einzeldatei, kein Dialog mehr.

### **Q: Wie zurück zu allen Dateien nach Suche?**
**A:** Suchfeld leeren (Backspace oder ×-Button)

---

## 🎬 Video-Tutorial (Gedanklich)

```
0:00 - Intro: Was ist neu?
0:30 - File Browser Tour
1:00 - Tastatur-Navigation Demo
1:30 - Suche & Filter
2:00 - Progress Bar Klick
2:30 - Auto-Ordner-Erkennung
3:00 - Pro-Tipps
3:30 - Outro
```

---

## 📚 Weitere Ressourcen

- **Vollständige Dokumentation:** [UPDATE_v2.0.md](UPDATE_v2.0.md)
- **Konzept & Roadmap:** [NAVIGATION_CONCEPT.md](NAVIGATION_CONCEPT.md)
- **Tastaturkürzel:** `F1` im Programm
- **Troubleshooting:** [TROUBLESHOOTING_PYINSTALLER.md](TROUBLESHOOTING_PYINSTALLER.md)

---

## 🎉 Los geht's!

```bash
# Starten:
python fits_viewer.py

# Mit Datei (Auto-Ordner-Erkennung!):
python fits_viewer.py test_galaxy.fits

# Oder per Doppelklick auf .fits Datei
```

**Viel Erfolg mit v2.0! 🔭✨**

---

*Hinweis: Alle Features sind rückwärtskompatibel mit v1.1. Deine bestehenden Workflows funktionieren weiterhin!*
