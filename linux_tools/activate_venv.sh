#!/bin/bash
# FITS Viewer - Aktiviert das Virtual Environment

echo "============================================"
echo "FITS Viewer - Virtual Environment"
echo "============================================"
echo ""
echo "Aktiviere .venv aus parent-Verzeichnis..."

# Prüfe ob .venv im parent existiert
if [ ! -d "../.venv" ]; then
    echo "FEHLER: ../.venv existiert nicht!"
    echo ""
    echo "Erstelle neues Virtual Environment im parent-Verzeichnis..."
    cd ..
    python3 -m venv .venv
    cd fits_viewer_app
    
    if [ $? -ne 0 ]; then
        echo "FEHLER: Konnte ../.venv nicht erstellen!"
        exit 1
    fi
    
    echo "Installiere Abhängigkeiten..."
    source ../.venv/bin/activate
    pip install --upgrade pip
    pip install PyQt5 matplotlib numpy astropy
    
    echo ""
    echo "../.venv erfolgreich erstellt und konfiguriert!"
else
    source ../.venv/bin/activate
    echo "✓ ../.venv aktiviert"
fi

echo ""
echo "Python: $(which python)"
echo "Version: $(python --version)"
echo ""
echo "Installierte Pakete:"
pip list | grep -E "PyQt5|matplotlib|numpy|astropy"
echo ""
echo "============================================"
echo "FITS Viewer starten:"
echo "  python fits_viewer.py"
echo "  python fits_viewer.py test_galaxy.fits"
echo ""
echo "Zum Deaktivieren: deactivate"
echo "============================================"
