#!/usr/bin/env python3
"""
Test actual startup time with window display
"""

import time
import sys

# Measure just the import time
start_time = time.time()

if len(sys.argv) > 1 and sys.argv[1] == 'original':
    # Test original version startup
    print("Testing original version startup...")
    import numpy as np
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
    from matplotlib.figure import Figure
    from astropy.io import fits
    from astropy.wcs import WCS
    from astropy.stats import sigma_clipped_stats
    from astropy.visualization import (ImageNormalize, MinMaxInterval, 
                                       ZScaleInterval, PercentileInterval,
                                       SqrtStretch, LogStretch, PowerStretch,
                                       AsinhStretch, LinearStretch)
    import_time = time.time() - start_time
    print(f"All imports loaded: {import_time:.3f}s")
else:
    # Test fast version
    print("Testing optimized version startup...")
    from PyQt5.QtWidgets import QApplication
    
    # Only essential imports initially
    import_time = time.time() - start_time
    print(f"Essential imports: {import_time:.3f}s")
    
    # Now test lazy loading
    lazy_start = time.time()
    from fits_viewer_fast import get_numpy, get_matplotlib, get_astropy
    
    # Load modules
    get_numpy()
    get_matplotlib() 
    get_astropy()
    
    total_lazy = time.time() - lazy_start
    total_time = time.time() - start_time
    
    print(f"Lazy loading: {total_lazy:.3f}s")
    print(f"Total time: {total_time:.3f}s")
    print(f"Window can show after: {import_time:.3f}s")
    print(f"Ready for use after: {total_time:.3f}s")