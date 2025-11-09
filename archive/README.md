# Archive - Alte Versionen

Dieses Verzeichnis enthält alte Versionen und experimentelle Varianten des FITS Viewers.

## 📦 Inhalt

- `fits_viewer_backup.py` - Backup der vorherigen Version
- `fits_viewer_clean.py` - Experimentelle "Clean" Version
- `fits_viewer_fast.py` - Performance-optimierte Variante
- `fits_viewer_original.py` - Ursprüngliche Version vor Refactoring
- `fits_viewer_quiet.py` - Version mit Qt-Warning-Unterdrückung
- `qt_warning_suppressor.py` - Hilfsskript für Qt-Warnungen

## ⚠️ Hinweis

Diese Dateien sind **nicht mehr aktiv in Verwendung**.

Die aktuelle, produktive Version ist:
```
../fits_viewer.py
```

## 🔍 Verwendung

Nur zu Referenzzwecken oder wenn Sie alte Features vergleichen möchten:

```bash
python3 fits_viewer_original.py test.fits
```

## 🗑️ Aufräumen

Falls Sie Speicherplatz benötigen, können diese Dateien gelöscht werden:
```bash
rm archive/*.py
```

Die Hauptanwendung (`../fits_viewer.py`) bleibt davon unberührt.
