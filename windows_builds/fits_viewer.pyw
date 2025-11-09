#!/usr/bin/env python3
"""
FITS Viewer Windows Launcher (ohne Konsolenfenster)
Diese .pyw Datei startet den FITS Viewer ohne ein sichtbares Konsolen-Fenster
Perfekt für Desktop-Verknüpfungen und Datei-Assoziationen unter Windows
"""

import sys
import os
import subprocess

# Setze Umgebungsvariablen
os.environ['QT_LOGGING_RULES'] = '*.debug=false;qt.qpa.*=false'
os.environ['MPLBACKEND'] = 'Qt5Agg'

# Ermittle das Verzeichnis dieses Scripts
script_dir = os.path.dirname(os.path.abspath(__file__))
fits_viewer_path = os.path.join(script_dir, 'fits_viewer.py')

# Prüfe ob fits_viewer.py existiert
if not os.path.exists(fits_viewer_path):
    import tkinter as tk
    from tkinter import messagebox
    root = tk.Tk()
    root.withdraw()
    messagebox.showerror("FITS Viewer Fehler", 
                        f"fits_viewer.py wurde nicht gefunden!\n\nErwartet in:\n{script_dir}")
    sys.exit(1)

# Starte fits_viewer.py direkt (ohne neues Konsolenfenster)
try:
    # Importiere und starte die Hauptanwendung direkt
    sys.path.insert(0, script_dir)
    
    # Lade das Modul und starte main()
    import importlib.util
    spec = importlib.util.spec_from_file_location("fits_viewer", fits_viewer_path)
    fits_viewer_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fits_viewer_module)
    
    # Starte die main() Funktion
    fits_viewer_module.main()
    
except Exception as e:
    import tkinter as tk
    from tkinter import messagebox
    root = tk.Tk()
    root.withdraw()
    messagebox.showerror("FITS Viewer Fehler", 
                        f"Fehler beim Starten:\n\n{str(e)}\n\n"
                        f"Stellen Sie sicher, dass alle Abhängigkeiten installiert sind:\n"
                        f"pip install PyQt5 matplotlib astropy numpy")
    sys.exit(1)
