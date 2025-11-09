# FITS Viewer v2.0 - Enhanced Navigation 🚀

Ein professioneller FITS-Dateibetrachter für astronomische Bilder mit PyQt5 GUI.

## ✨ **NEU in v2.0** (November 2025)

🎉 **Massive Navigation-Verbesserungen!**

- 📁 **File Browser Panel** - Linke Seitenleiste mit Liste aller Dateien
- 🔍 **Live-Suche** - Echtzeit-Filter im File Browser
- 📊 **Progress Bar** - Klickbare Positions-Anzeige
- ⚡ **Erweiterte Shortcuts** - Home/End/PageUp/Down/Ctrl+G
- 🎯 **Auto-Ordner-Erkennung** - Lädt Kontext automatisch
- 🗂️ **3 Sortier-Modi** - Name, Datum, Größe

👉 **[Quick Start Guide v2.0](docs/QUICKSTART_v2.0.md)**  
👉 **[Vollständige v2.0 Dokumentation](docs/UPDATE_v2.0.md)**

## 🚀 Schnellstart

```bash
# Python direkt (benötigt PyQt5, matplotlib, numpy, astropy)
python3 fits_viewer.py
python3 fits_viewer.py image.fits

# Mit Virtual Environment
source ../.venv/bin/activate
python fits_viewer.py tests/test_galaxy.fits

# Ordner öffnen (NEU!)
python fits_viewer.py  # Dann: Ctrl+Shift+O
```

## ⚡ Quick Navigation (v2.0)

```
Tastatur:
  ←  →       Vorherige/Nächste Datei
  Home / End Erste/Letzte Datei
  Page ↑ ↓   10 Dateien springen
  Ctrl+G     Springe zu Datei #...
  Ctrl+F     Suche fokussieren
  F5         Ordner neu laden

File Browser:
  Klick      Datei laden
  [⏮◄►⏭]    Quick-Navigation
  🔍         Live-Suche
  ○●○        Sortier-Modi

Progress Bar:
  Klick      Sprung zu Position
```

## 📁 Verzeichnisstruktur

```
fits_viewer_app/
├── fits_viewer.py          # Hauptanwendung
├── requirements.txt        # Python-Abhängigkeiten
├── README.md              # Diese Datei
│
├── archive/               # Alte Versionen
├── docs/                  # Dokumentation
├── linux_tools/           # Linux/Unix Installer & Tools
├── tests/                 # Test-Dateien & Benchmarks
└── windows_builds/        # Windows .exe Build-Skripte
```

## 📚 Dokumentation

### **v2.0 Dokumentation (NEU!)**
- 🚀 **[QUICKSTART_v2.0.md](docs/QUICKSTART_v2.0.md)** - 60-Sekunden Einstieg
- 📖 **[UPDATE_v2.0.md](docs/UPDATE_v2.0.md)** - Vollständige Feature-Liste
- 🎯 **[NAVIGATION_CONCEPT.md](docs/NAVIGATION_CONCEPT.md)** - Konzept & Roadmap

### Weitere Dokumentation
- `FOLDER_NAVIGATION.md` - Ordner-Navigation Feature (v1.1)
- `README_WINDOWS.md` - Windows-Anleitung
- `README_STANDALONE.md` - Standalone .exe erstellen
- `TROUBLESHOOTING_PYINSTALLER.md` - Build-Probleme
- `VENV_LOCATION.md` - Virtual Environment Struktur

A comprehensive FITS file viewer with seamless file integration, powerful astronomical image analysis, and **advanced navigation features** (v2.0).

## Features

### 🆕 **Navigation Features (v2.0)**
- **File Browser Panel**: Scrollbare Liste aller FITS-Dateien mit Live-Suche
- **3 Sortier-Modi**: Name (alphabetisch), Datum (neueste zuerst), Größe (größte zuerst)
- **Progress Bar**: Klickbare Positions-Anzeige mit visuellem Feedback
- **Auto-Ordner-Erkennung**: Lädt automatisch Ordner-Kontext beim Öffnen
- **Erweiterte Shortcuts**: Home/End (erste/letzte), PageUp/Down (±10), Ctrl+G (Jump)
- **Quick Navigation**: First/Prev/Next/Last Buttons im File Browser
- **Smart Search**: Echtzeit-Filter mit Ctrl+F Fokus-Shortcut

### 🔍 **Core Viewing Features**
- **Auto-stretching**: Intelligent image enhancement with multiple algorithms
  - ZScale (astronomical standard)
  - Percentile-based (95%, 99%, 99.5%, 99.9%)
  - Min/Max scaling
- **Multiple color maps**: Gray, Viridis, Plasma, Inferno, Hot, Cool, and more (17 total)
- **Stretch algorithms**: Linear, Square root, Logarithmic, Power, Asinh
- **Zoom and pan**: Mouse wheel zoom, click-and-drag panning
- **Multiple HDU support**: Browse all extensions in FITS files

### 📊 **Analysis Tools**
- **Real-time pixel inspection**: Mouse-over pixel coordinates and values
- **Image statistics**: Mean, median, standard deviation with sigma clipping
- **Histogram display**: Visual data distribution analysis
- **Manual stretch controls**: Fine-tune display parameters
- **FITS header viewer**: Complete metadata display

### 🌌 **Astronomical Features**
- **WCS coordinate support**: Display RA/Dec coordinates when available
- **World coordinate system**: Automatic detection and display
- **Multiple data types**: Support for all FITS data formats
- **Header analysis**: Complete FITS header information

### 🖥️ **User Interface**
- **Tabbed interface**: Organized panels for different information types
- **Resizable panels**: Customize your workspace
- **Status bar**: Real-time coordinate and value display
- **File browser integration**: Double-click to open FITS files

## Installation

### Quick Install

1. **Download the files**:
   ```bash
   # Navigate to the directory containing the FITS viewer files
   cd /home/smb/03_temp/04_Development/Python
   ```

2. **Run the installation script**:
   ```bash
   # For current user installation (recommended)
   ./install_fits_viewer.sh
   
   # For system-wide installation (requires sudo)
   sudo ./install_fits_viewer.sh
   ```

3. **Restart your file manager** or log out and back in to activate file associations.

### Manual Installation

If you prefer to install manually:

1. **Install Python dependencies**:
   ```bash
   pip3 install --user numpy matplotlib PyQt5 astropy
   ```

2. **Install the executable**:
   ```bash
   cp fits_viewer.py ~/.local/bin/fits_viewer
   chmod +x ~/.local/bin/fits_viewer
   ```

3. **Install desktop integration**:
   ```bash
   cp fits-viewer.desktop ~/.local/share/applications/
   cp fits-viewer.xml ~/.local/share/mime/packages/
   update-mime-database ~/.local/share/mime
   update-desktop-database ~/.local/share/applications
   xdg-mime default fits-viewer.desktop application/fits
   ```

## Usage

### Opening FITS Files

1. **Double-click method**: Simply double-click any `.fits`, `.fit`, or `.fts` file in your file manager
2. **Command line**: `fits_viewer filename.fits`
3. **File dialog**: Run `fits_viewer` without arguments to open a file browser

### Interface Guide

#### Main Image Panel
- **Zoom**: Use mouse wheel or zoom buttons
- **Pan**: Click and drag to move around the image
- **Reset**: Click "Reset View" to return to full image view

#### Control Panel
- **HDU Selection**: Choose which FITS extension to view
- **Colormap**: Select color scheme for display
- **Stretch**: Choose mathematical transformation
- **Interval**: Set data range calculation method
- **Auto-stretch**: Enable/disable automatic contrast enhancement

#### Information Tabs

1. **Header Tab**: Complete FITS header with all metadata
2. **Statistics Tab**: 
   - Image dimensions and data type
   - Statistical measures (min, max, mean, median, std dev)
   - Histogram visualization
   - WCS information (if available)
3. **Tools Tab**:
   - Real-time pixel information
   - Manual stretch controls
   - Custom display parameters

### Keyboard Shortcuts

- **Zoom In**: Ctrl + Plus
- **Zoom Out**: Ctrl + Minus
- **Reset View**: Ctrl + R
- **Open File**: Ctrl + O

## Testing the Installation

Create a test FITS file to verify everything works:

```bash
python3 create_test_fits.py
```

This creates `test_galaxy.fits` with:
- Synthetic galaxy image
- Multiple HDUs
- Realistic WCS coordinates
- Proper FITS headers

Then test by double-clicking the file or running:
```bash
fits_viewer test_galaxy.fits
```

## Troubleshooting

### Common Issues

**"Import errors" when running**:
- Ensure all Python packages are installed: `pip3 install --user numpy matplotlib PyQt5 astropy`
- Check Python version: `python3 --version` (requires Python 3.6+)

**FITS files don't open on double-click**:
- Restart your file manager: `nautilus -q && nautilus &` (for GNOME)
- Check MIME associations: `xdg-mime query default application/fits`
- Re-run: `xdg-mime default fits-viewer.desktop application/fits`

**fits_viewer command not found**:
- Add to PATH: `export PATH="$HOME/.local/bin:$PATH"`
- Or run directly: `~/.local/bin/fits_viewer`

**PyQt5 installation issues on Ubuntu**:
```bash
sudo apt update
sudo apt install python3-pyqt5 python3-pyqt5-dev
```

### System Requirements

- **OS**: Ubuntu 18.04+ (or any modern Linux distribution)
- **Python**: 3.6 or higher
- **Memory**: 2GB+ RAM (for large FITS files)
- **Display**: Any resolution (GUI adapts automatically)

### Dependencies

- **astropy**: FITS file handling and WCS support
- **numpy**: Numerical computations
- **matplotlib**: Image display and plotting
- **PyQt5**: GUI framework

## Advanced Usage

### Command Line Options

```bash
fits_viewer                    # Open file dialog
fits_viewer image.fits         # Open specific file
fits_viewer --help            # Show help information
```

### Supported File Formats

- `.fits` - Standard FITS files
- `.fit` - Alternative FITS extension
- `.fts` - Alternative FITS extension
- Compressed FITS files (if supported by astropy)

### Performance Tips

- For very large FITS files (>1GB), the initial load may take a moment
- Use manual stretch controls for fine-tuning specific data ranges
- The histogram updates automatically when changing HDUs or stretch parameters
- WCS coordinate display appears in the status bar when available

## File Association Details

The installer creates these associations:
- **MIME types**: `application/fits` and `image/fits`
- **File extensions**: `.fits`, `.fit`, `.fts` (case insensitive)
- **Desktop integration**: Appears in "Open with" menus
- **Default application**: Set as default for FITS files

## Uninstalling

To remove the FITS viewer:

```bash
# Remove executable
rm ~/.local/bin/fits_viewer

# Remove desktop integration
rm ~/.local/share/applications/fits-viewer.desktop
rm ~/.local/share/mime/packages/fits-viewer.xml

# Update databases
update-mime-database ~/.local/share/mime
update-desktop-database ~/.local/share/applications

# Reset MIME associations
xdg-mime default "" application/fits
```

## Contributing

This FITS viewer is designed to be a comprehensive tool for astronomical image analysis. Feel free to enhance it with additional features like:

- Multi-extension image comparison
- Photometry tools
- Region selection and analysis
- Export capabilities
- Additional stretch algorithms
- Custom color map creation

## License

This software is provided as-is for educational and research purposes. Feel free to modify and distribute according to your needs.

---

**Enjoy exploring the universe with your new FITS viewer!** 🌌✨