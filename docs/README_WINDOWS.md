# FITS Viewer - Windows Anleitung

Ein professioneller FITS-Dateibetrachter für Windows mit vollständiger GUI-Unterstützung.

## 🚀 Schnellstart für Windows

### Voraussetzungen

1. **Python Installation**
   - Python 3.8 oder höher von [python.org](https://www.python.org/downloads/)
   - ⚠️ **Wichtig:** Bei der Installation "Add Python to PATH" aktivieren!

### Installation (Methode 1: Automatisch)

1. Doppelklick auf `install_windows.bat`
2. Warten Sie, bis die Installation abgeschlossen ist
3. Fertig! 🎉

**Was wird installiert:**
- PyQt5 (GUI Framework)
- matplotlib (Visualisierung)
- numpy (Numerische Berechnungen)
- astropy (FITS-Datei-Unterstützung)

**Optional mit Administrator-Rechten:**
- Datei-Assoziationen für .fits, .fit, .fts Dateien
- Desktop-Verknüpfung "FITS Viewer"

### Installation (Methode 2: Manuell)

Öffnen Sie die Eingabeaufforderung (cmd) und führen Sie aus:

```cmd
pip install PyQt5 matplotlib numpy astropy
```

## 📖 Verwendung

### Methode 1: Doppelklick auf FITS-Datei
Nach der Installation mit Administrator-Rechten:
- Doppelklick auf eine `.fits` oder `.fit` Datei
- Der FITS Viewer öffnet automatisch

### Methode 2: Desktop-Verknüpfung
- Doppelklick auf die Desktop-Verknüpfung "FITS Viewer"
- Datei über "Load FITS File" Button öffnen

### Methode 3: Launcher-Dateien

**Mit Konsolenfenster (für Debugging):**
```cmd
fits_viewer.bat
fits_viewer.bat C:\Pfad\zur\datei.fits
```

**Ohne Konsolenfenster (saubere GUI):**
```cmd
fits_viewer.pyw
```
Oder einfach Doppelklick auf `fits_viewer.pyw`

### Methode 4: Direkt mit Python
```cmd
python fits_viewer.py
python fits_viewer.py C:\Pfad\zur\datei.fits
```

## ✨ Features

- 📊 **Multiple HDUs**: Wechseln zwischen verschiedenen HDU-Einheiten
- 🎨 **17 Colormaps**: gray, viridis, plasma, inferno, magma, hot, cool, und mehr
- 📐 **Stretching**: Linear, Sqrt, Log, Power, Asinh
- 📏 **Intervals**: ZScale, MinMax, Percentile (95%, 99%, 99.5%, 99.9%)
- 🔍 **Zoom & Pan**: Mausrad-Zoom, Ansicht zurücksetzen
- 📈 **Statistiken**: Mean, Median, Std Dev mit sigma-clipping
- 📊 **Histogram**: Automatische Pixel-Wert-Verteilung
- 🗺️ **WCS Support**: Weltkoordinaten (RA/Dec) wenn vorhanden
- 📝 **Header-Anzeige**: Vollständiger FITS-Header lesbar
- 🖱️ **Pixel-Info**: Live-Anzeige von X, Y, Wert beim Maus-Hover
- 🎯 **Manuelles Stretching**: Präzise Min/Max-Wert-Kontrolle

## 🎯 Tastenkombinationen & Maus

- **Mausrad**: Zoom in/out
- **Linke Maustaste + Ziehen**: Bild verschieben (Pan)
- **Maus-Hover**: Zeigt Pixel-Koordinaten und Wert

## 🔧 Fehlerbehebung

### "Python wurde nicht gefunden"
- Python wurde nicht zu PATH hinzugefügt
- Neuinstallation mit aktivierter "Add Python to PATH" Option
- Oder manuell Python zum System-PATH hinzufügen

### "Module nicht gefunden" Fehler
Installieren Sie die fehlenden Pakete:
```cmd
pip install PyQt5 matplotlib numpy astropy
```

### Programm startet, aber mit Fehlermeldung
Öffnen Sie `fits_viewer.bat` statt `fits_viewer.pyw` um Fehlermeldungen zu sehen

### Qt-Warnungen in der Konsole
- Normal und harmlos
- Verwenden Sie `fits_viewer.pyw` für eine saubere GUI ohne Konsole

### "Keine gültige Win32-Anwendung"
- Python-Version (32-bit vs 64-bit) stimmt nicht überein
- Deinstallieren und richtige Python-Version installieren

## 📁 Dateien im Paket

| Datei | Beschreibung | Plattform |
|-------|-------------|-----------|
| `fits_viewer.py` | Hauptanwendung | Alle |
| `fits_viewer.bat` | Windows Launcher (mit Konsole) | Windows |
| `fits_viewer.pyw` | Windows Launcher (ohne Konsole) | Windows |
| `install_windows.bat` | Automatisches Installationsskript | Windows |
| `fits_viewer_silent` | Linux/Mac Launcher | Linux/Mac |
| `install_fits_viewer.sh` | Linux/Mac Installation | Linux/Mac |
| `test_galaxy.fits` | Beispiel FITS-Datei | Alle |

## 🐧 Linux/Mac Benutzer

Für Linux oder macOS verwenden Sie stattdessen:
```bash
./install_fits_viewer.sh
./fits_viewer_silent test_galaxy.fits
```

## 📝 Hinweise

- **Performance**: Erste Öffnung kann etwas dauern (matplotlib wird geladen)
- **Große Dateien**: FITS-Würfel werden automatisch auf die erste 2D-Ebene reduziert
- **Speicher**: Große FITS-Dateien benötigen entsprechend RAM
- **WCS**: Weltkoordinaten werden automatisch erkannt wenn im Header vorhanden

## 🆘 Support & Weitere Informationen

Bei Problemen prüfen Sie:
1. Python-Version: `python --version` (sollte ≥ 3.8 sein)
2. Installierte Pakete: `pip list`
3. Öffnen Sie `fits_viewer.bat` für detaillierte Fehlermeldungen

## 📜 Lizenz

Dieses Tool ist frei verwendbar für wissenschaftliche und private Zwecke.

---

**Viel Erfolg beim Betrachten Ihrer FITS-Dateien! 🔭✨**
