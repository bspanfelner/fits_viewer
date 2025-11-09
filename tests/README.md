# Tests & Benchmarks

Test-Dateien, Beispieldaten und Performance-Benchmarks.

## 📊 Inhalt

### Test-Daten
- `test_galaxy.fits` - Beispiel FITS-Datei (1.4 MB)

### Test-Skripte
- `test_startup.py` - Startup-Zeit Messung
- `test_installation.sh` - Installation verifizieren
- `create_test_fits.py` - Erstellt synthetische Test-FITS

### Benchmarks
- `benchmark_performance.py` - Performance-Messungen

## 🧪 Verwendung

### Test-Datei nutzen

```bash
# Von fits_viewer_app/
python fits_viewer.py tests/test_galaxy.fits

# Von tests/
python ../fits_viewer.py test_galaxy.fits
```

### Neue Test-FITS erstellen

```python
python create_test_fits.py
```

Erstellt verschiedene Test-FITS:
- Verschiedene Größen
- Multi-HDU Dateien
- Verschiedene Datentypen

### Startup-Benchmark

```bash
python test_startup.py
```

Misst:
- Import-Zeit
- Lazy-Loading Effektivität
- GUI-Startup-Dauer

### Installation testen

```bash
./test_installation.sh
```

Prüft:
- Python-Pakete installiert
- Ausführbarkeit
- Desktop-Integration

## 📈 Benchmark-Ergebnisse

Typische Werte (Referenz-System):
```
Startup-Zeit: ~2.5s
Import-Zeit: ~1.8s
GUI-Init: ~0.7s
```

Mit Lazy Loading (optimiert):
```
Startup-Zeit: ~0.8s  (3x schneller!)
Import-Zeit: ~0.1s
GUI-Init: ~0.7s
```

## 🎯 Neue Tests hinzufügen

```bash
cd tests
# Erstelle neue Test-Datei
vim test_neues_feature.py
```

## 🔍 Debugging

Wenn Tests fehlschlagen:

```bash
# Verbose-Modus
python test_startup.py --verbose

# Mit Profiling
python -m cProfile -s cumtime test_startup.py
```

## 📝 Test-FITS-Spezifikationen

`test_galaxy.fits`:
- Format: Primary HDU mit Image
- Dimensionen: 1024x1024
- Datentyp: float32
- Header: Standard FITS + WCS
