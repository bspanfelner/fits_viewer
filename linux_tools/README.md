# Linux/Unix Tools

Installation und Launcher-Skripte für Linux/Unix-Systeme.

## 🐧 Inhalt

### Installation
- `install_fits_viewer.sh` - System-weite Installation
- `install_fits_viewer_venv.sh` - Installation mit Virtual Environment

### Launcher
- `fits_viewer_silent` - Launcher ohne Qt-Warnungen (empfohlen)
- `activate_venv.sh` - Virtual Environment Aktivierung

### Desktop-Integration
- `fits-viewer.desktop` - Desktop-Entry für Anwendungsmenü
- `fits-viewer.xml` - MIME-Type-Registrierung für .fits Dateien

## 🚀 Verwendung

### Einfache Installation

```bash
cd linux_tools
./install_fits_viewer.sh
```

**Was wird installiert:**
- Python-Abhängigkeiten (PyQt5, matplotlib, numpy, astropy)
- Desktop-Eintrag (Anwendungsmenü)
- MIME-Type-Registrierung (.fits Doppelklick)
- Launcher in `~/.local/bin/`

### Mit Virtual Environment

```bash
./install_fits_viewer_venv.sh
```

Isoliert alle Pakete in einem venv.

### Silent Launcher

```bash
./fits_viewer_silent image.fits
```

Unterdrückt Qt-Warnungen für saubere Ausgabe.

## 📝 Nach Installation

```bash
# Direkt aus Terminal
fits_viewer image.fits

# Oder: Doppelklick auf .fits Datei im Dateimanager
```

## 🔧 Deinstallation

```bash
rm ~/.local/bin/fits_viewer
rm ~/.local/share/applications/fits-viewer.desktop
rm ~/.local/share/mime/packages/fits-viewer.xml
update-desktop-database ~/.local/share/applications
update-mime-database ~/.local/share/mime
```
