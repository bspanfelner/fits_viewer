#!/usr/bin/env python3
"""
Fast-loading FITS File Viewer - Qt Warning Suppressed
Optimized version that starts quickly and loads modules only when needed.
Suppresses Qt warnings for a clean user experience.
"""

import sys
import os
import argparse
import time
import warnings

# Suppress Qt warnings at the C++ level
os.environ['QT_LOGGING_RULES'] = '*.debug=false;qt.qpa.*=false'
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = ''

# Suppress Python warnings
warnings.filterwarnings('ignore', category=UserWarning)
warnings.filterwarnings('ignore', category=DeprecationWarning)
warnings.filterwarnings('ignore', message='.*QSocketNotifier.*')

# Install custom warning filter for Qt messages
import io
from contextlib import redirect_stderr

class QtWarningFilter:
    def __init__(self):
        self.buffer = io.StringIO()
        
    def write(self, s):
        # Filter out Qt warnings but keep other messages
        if 'QSocketNotifier' not in s and 'qt.qpa' not in s:
            sys.stderr.write(s)
        
    def flush(self):
        pass

# Install the filter early
sys.stderr = QtWarningFilter()
import warnings

# Comprehensive Qt warning suppression
def setup_qt_environment():
    """Set up Qt environment to minimize warnings"""
    qt_vars = {
        'QT_LOGGING_RULES': '*.debug=false;qt.qpa.*=false;qt.pointer.*=false;qt.network.*=false',
        'QT_ASSUME_STDERR_HAS_CONSOLE': '1',
        'QT_AUTO_SCREEN_SCALE_FACTOR': '1',
        'QT_ENABLE_HIGHDPI_SCALING': '1'
    }
    
    for var, value in qt_vars.items():
        os.environ.setdefault(var, value)

# Filtered stderr to suppress Qt warnings
class QtWarningFilter:
    def __init__(self, original_stderr):
        self.original_stderr = original_stderr
        self.qt_warnings = [
            'QSocketNotifier: Can only be used with threads started with QThread',
            'QObject::connect: Cannot queue arguments',
            'QPixmap: It is not safe to use pixmaps outside the GUI thread',
            'QObject::moveToThread:',
            'Qt: Session management error:',
            'libpng warning:'
        ]
        
    def write(self, data):
        # Filter out Qt warnings that don't affect functionality
        if not any(warning in data for warning in self.qt_warnings):
            self.original_stderr.write(data)
        
    def flush(self):
        self.original_stderr.flush()

# Set up Qt environment and install warning filter
setup_qt_environment()
warnings.filterwarnings('ignore', category=UserWarning, module='matplotlib')
warnings.filterwarnings('ignore', category=RuntimeWarning)

# Install Qt warning filter
_original_stderr = sys.stderr
sys.stderr = QtWarningFilter(_original_stderr)

# Import only essential GUI components for fast startup
from PyQt5.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, 
                             QWidget, QPushButton, QLabel, QComboBox,
                             QTextEdit, QSplitter, QGroupBox, QGridLayout,
                             QCheckBox, QSpinBox, QDoubleSpinBox, QMessageBox,
                             QFileDialog, QTabWidget, QProgressBar)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont

# Global variables for lazy-loaded modules
_numpy = None
_matplotlib_pyplot = None
_matplotlib_figure = None
_matplotlib_canvas = None
_astropy_fits = None
_astropy_wcs = None
_astropy_stats = None
_astropy_visualization = None

def get_numpy():
    global _numpy
    if _numpy is None:
        import numpy as np
        _numpy = np
    return _numpy

def get_matplotlib():
    global _matplotlib_pyplot, _matplotlib_figure, _matplotlib_canvas
    if _matplotlib_pyplot is None:
        import matplotlib
        # Use Agg backend first to avoid Qt threading issues
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        
        # Now switch to Qt5Agg for interactive use
        matplotlib.use('Qt5Agg')
        from matplotlib.figure import Figure
        from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
        
        _matplotlib_pyplot = plt
        _matplotlib_figure = Figure
        _matplotlib_canvas = FigureCanvas
    return _matplotlib_pyplot, _matplotlib_figure, _matplotlib_canvas

def get_astropy():
    global _astropy_fits, _astropy_wcs, _astropy_stats, _astropy_visualization
    if _astropy_fits is None:
        try:
            from astropy.io import fits
            from astropy.wcs import WCS
            from astropy.stats import sigma_clipped_stats
            from astropy.visualization import (ImageNormalize, MinMaxInterval, 
                                               ZScaleInterval, PercentileInterval,
                                               SqrtStretch, LogStretch, PowerStretch,
                                               AsinhStretch, LinearStretch)
            _astropy_fits = fits
            _astropy_wcs = WCS
            _astropy_stats = sigma_clipped_stats
            _astropy_visualization = {
                'ImageNormalize': ImageNormalize,
                'MinMaxInterval': MinMaxInterval,
                'ZScaleInterval': ZScaleInterval,
                'PercentileInterval': PercentileInterval,
                'SqrtStretch': SqrtStretch,
                'LogStretch': LogStretch,
                'PowerStretch': PowerStretch,
                'AsinhStretch': AsinhStretch,
                'LinearStretch': LinearStretch
            }
        except ImportError as e:
            QMessageBox.critical(None, 'Error', f"Required astronomy packages not found: {e}\nPlease install with: pip install astropy")
            sys.exit(1)
    return _astropy_fits, _astropy_wcs, _astropy_stats, _astropy_visualization


# No background threading to avoid Qt issues - all loading in main thread


class FITSViewer(QMainWindow):
    def __init__(self, fits_file=None):
        super().__init__()
        self.fits_file = fits_file
        self.fits_data = None
        self.fits_header = None
        self.wcs = None
        self.current_hdu = 0
        self.zoom_factor = 1.0
        self.pan_x = 0
        self.pan_y = 0
        self.modules_loaded = False
        self.matplotlib_ready = False
        
        # Colormap options (lightweight)
        self.colormaps = ['gray', 'viridis', 'plasma', 'inferno', 'magma', 'hot', 
                         'cool', 'spring', 'summer', 'autumn', 'winter', 'bone',
                         'copper', 'pink', 'jet', 'rainbow', 'turbo']
        
        # Lazy-loaded options
        self.stretches = None
        self.intervals = None
        
        # Matplotlib components (lazy-loaded)
        self.figure = None
        self.canvas = None
        self.ax = None
        self.hist_figure = None
        self.hist_canvas = None
        self.hist_ax = None
        
        # Initialize UI first (fast)
        self.init_ui()
        
        # Show window immediately for better perceived performance
        self.show()
        
        # Use QTimer to load modules in main thread after window is shown
        # This prevents Qt threading issues
        if fits_file:
            # Load modules and file after window is shown
            QTimer.singleShot(50, lambda: self.load_modules_and_file_main_thread(fits_file))
        else:
            # Defer loading until needed
            pass
    
    def load_modules_and_file_main_thread(self, fits_file):
        """Load modules and file in main thread to avoid Qt issues"""
        self.statusBar().showMessage('Loading modules...')
        QApplication.processEvents()
        
        # Load all modules in main thread
        get_numpy()
        get_astropy()
        self.init_astronomy_options()
        self.modules_loaded = True
        
        # Now load the file
        self.load_fits_file(fits_file)
    
    def update_loading_status(self, message):
        """Update status bar with loading progress"""
        self.statusBar().showMessage(message)
    
    def on_modules_loaded(self):
        """Called when background loading is complete"""
        self.modules_loaded = True
        self.init_astronomy_options()
        self.statusBar().showMessage('Ready to load FITS files')
    
    def init_astronomy_options(self):
        """Initialize astronomy-specific options after modules are loaded"""
        fits, WCS, sigma_clipped_stats, vis = get_astropy()
        
        # Initialize stretch options
        self.stretches = {
            'Linear': vis['LinearStretch'](),
            'Sqrt': vis['SqrtStretch'](),
            'Log': vis['LogStretch'](),
            'Power': vis['PowerStretch'](2.0),
            'Asinh': vis['AsinhStretch']()
        }
        
        # Initialize interval options
        self.intervals = {
            'ZScale': vis['ZScaleInterval'](),
            'MinMax': vis['MinMaxInterval'](),
            '99%': vis['PercentileInterval'](99),
            '99.5%': vis['PercentileInterval'](99.5),
            '99.9%': vis['PercentileInterval'](99.9),
            '95%': vis['PercentileInterval'](95)
        }
    
    def ensure_modules_loaded(self):
        """Ensure modules are loaded before use - main thread only"""
        if not self.modules_loaded:
            self.statusBar().showMessage('Loading required modules...')
            QApplication.processEvents()  # Update UI
            
            try:
                get_numpy()
                get_astropy()
                self.init_astronomy_options()
                self.modules_loaded = True
                self.statusBar().showMessage('Modules loaded')
            except Exception as e:
                self.statusBar().showMessage(f'Error loading modules: {str(e)}')
                QMessageBox.warning(self, 'Loading Error', f'Some modules failed to load: {str(e)}')
    
    def ensure_matplotlib_ready(self):
        """Create matplotlib figures if not already created with proper Qt integration"""
        if not self.matplotlib_ready:
            try:
                # Load matplotlib in main thread to avoid Qt warnings
                self.statusBar().showMessage("Loading matplotlib...")
                QApplication.processEvents()
                
                plt, Figure, FigureCanvas = get_matplotlib()
                
                # Create main figure with Qt-friendly settings
                self.figure = Figure(figsize=(10, 8), tight_layout=True, facecolor='white')
                self.canvas = FigureCanvas(self.figure)
                self.canvas.setParent(self)  # Ensure proper Qt parent relationship
                self.ax = self.figure.add_subplot(111)
                
                # Replace placeholder
                self.plot_layout.removeWidget(self.loading_label)
                self.loading_label.deleteLater()
                self.plot_layout.addWidget(self.canvas)
                
                # Create histogram figure with Qt-friendly settings
                self.hist_figure = Figure(figsize=(4, 3), tight_layout=True, facecolor='white')
                self.hist_canvas = FigureCanvas(self.hist_figure)
                self.hist_canvas.setParent(self)  # Ensure proper Qt parent relationship
                self.hist_ax = self.hist_figure.add_subplot(111)
                
                # Replace histogram placeholder
                self.hist_layout.removeWidget(self.hist_placeholder)
                self.hist_placeholder.deleteLater()
                self.hist_layout.addWidget(self.hist_canvas)
                
                # Connect mouse events with error handling
                try:
                    self.canvas.mpl_connect('motion_notify_event', self.on_mouse_move)
                    self.canvas.mpl_connect('button_press_event', self.on_mouse_press)
                    self.canvas.mpl_connect('scroll_event', self.on_scroll)
                except Exception as e:
                    # Ignore connection errors that don't affect functionality
                    pass
                
                self.matplotlib_ready = True
                self.statusBar().showMessage("Matplotlib ready")
            except RuntimeError as e:
                if "main thread" in str(e):
                    # Defer matplotlib loading until we're definitely in main thread
                    QTimer.singleShot(100, self.ensure_matplotlib_ready)
                else:
                    self.statusBar().showMessage(f'Error setting up matplotlib: {str(e)}')
            except Exception as e:
                self.statusBar().showMessage(f'Error setting up matplotlib: {str(e)}')
                QMessageBox.warning(self, 'Matplotlib Error', f'Error setting up plots: {str(e)}')
    
    def init_ui(self):
        self.setWindowTitle('FITS Viewer')
        self.setGeometry(100, 100, 1400, 900)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QHBoxLayout(central_widget)
        
        # Create splitter for resizable panels
        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)
        
        # Left panel for image
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        
        # Image controls
        controls_layout = QHBoxLayout()
        
        self.load_btn = QPushButton('Load FITS File')
        self.load_btn.clicked.connect(self.load_file_dialog)
        controls_layout.addWidget(self.load_btn)
        
        controls_layout.addWidget(QLabel('HDU:'))
        self.hdu_combo = QComboBox()
        self.hdu_combo.currentIndexChanged.connect(self.change_hdu)
        controls_layout.addWidget(self.hdu_combo)
        
        controls_layout.addWidget(QLabel('Colormap:'))
        self.colormap_combo = QComboBox()
        self.colormap_combo.addItems(self.colormaps)
        self.colormap_combo.currentTextChanged.connect(self.update_display)
        controls_layout.addWidget(self.colormap_combo)
        
        controls_layout.addWidget(QLabel('Stretch:'))
        self.stretch_combo = QComboBox()
        self.stretch_combo.addItems(['Linear', 'Sqrt', 'Log', 'Power', 'Asinh'])
        self.stretch_combo.setCurrentText('Sqrt')
        self.stretch_combo.currentTextChanged.connect(self.update_display)
        controls_layout.addWidget(self.stretch_combo)
        
        controls_layout.addWidget(QLabel('Interval:'))
        self.interval_combo = QComboBox()
        self.interval_combo.addItems(['ZScale', 'MinMax', '99%', '99.5%', '99.9%', '95%'])
        self.interval_combo.setCurrentText('ZScale')
        self.interval_combo.currentTextChanged.connect(self.update_display)
        controls_layout.addWidget(self.interval_combo)
        
        self.auto_stretch_cb = QCheckBox('Auto-stretch')
        self.auto_stretch_cb.setChecked(True)
        self.auto_stretch_cb.stateChanged.connect(self.update_display)
        controls_layout.addWidget(self.auto_stretch_cb)
        
        controls_layout.addStretch()
        left_layout.addLayout(controls_layout)
        
        # Matplotlib placeholder (lazy-loaded)
        self.plot_widget = QWidget()
        self.plot_widget.setMinimumHeight(400)
        self.plot_layout = QVBoxLayout(self.plot_widget)
        
        # Loading label
        self.loading_label = QLabel('🔭 FITS Viewer Ready\n\nClick "Load FITS File" to start viewing astronomical images')
        self.loading_label.setAlignment(Qt.AlignCenter)
        self.loading_label.setStyleSheet('''
            QLabel { 
                color: #2c3e50; 
                font-size: 16px; 
                font-weight: bold;
                background-color: #ecf0f1;
                border: 2px dashed #95a5a6;
                border-radius: 10px;
                padding: 40px;
            }
        ''')
        self.plot_layout.addWidget(self.loading_label)
        
        left_layout.addWidget(self.plot_widget)
        
        # Zoom controls
        zoom_layout = QHBoxLayout()
        self.zoom_in_btn = QPushButton('Zoom In')
        self.zoom_in_btn.clicked.connect(lambda: self.zoom(1.2))
        zoom_layout.addWidget(self.zoom_in_btn)
        
        self.zoom_out_btn = QPushButton('Zoom Out')
        self.zoom_out_btn.clicked.connect(lambda: self.zoom(0.8))
        zoom_layout.addWidget(self.zoom_out_btn)
        
        self.reset_view_btn = QPushButton('Reset View')
        self.reset_view_btn.clicked.connect(self.reset_view)
        zoom_layout.addWidget(self.reset_view_btn)
        
        zoom_layout.addStretch()
        left_layout.addLayout(zoom_layout)
        
        splitter.addWidget(left_widget)
        
        # Right panel for information and tools
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        
        # Tabs for different information panels
        tab_widget = QTabWidget()
        
        # Header tab
        header_tab = QWidget()
        header_layout = QVBoxLayout(header_tab)
        self.header_text = QTextEdit()
        self.header_text.setReadOnly(True)
        self.header_text.setFont(QFont('Courier', 9))
        header_layout.addWidget(QLabel('FITS Header:'))
        header_layout.addWidget(self.header_text)
        tab_widget.addTab(header_tab, 'Header')
        
        # Statistics tab
        stats_tab = QWidget()
        stats_layout = QVBoxLayout(stats_tab)
        self.stats_text = QTextEdit()
        self.stats_text.setReadOnly(True)
        self.stats_text.setFont(QFont('Courier', 10))
        stats_layout.addWidget(QLabel('Image Statistics:'))
        stats_layout.addWidget(self.stats_text)
        
        # Histogram placeholder
        self.hist_widget = QWidget()
        self.hist_widget.setMinimumHeight(200)
        self.hist_layout = QVBoxLayout(self.hist_widget)
        self.hist_placeholder = QLabel('📊 Histogram will appear here')
        self.hist_placeholder.setAlignment(Qt.AlignCenter)
        self.hist_placeholder.setStyleSheet('QLabel { color: gray; font-style: italic; }')
        self.hist_layout.addWidget(self.hist_placeholder)
        
        stats_layout.addWidget(QLabel('Histogram:'))
        stats_layout.addWidget(self.hist_widget)
        
        tab_widget.addTab(stats_tab, 'Statistics')
        
        # Tools tab
        tools_tab = QWidget()
        tools_layout = QVBoxLayout(tools_tab)
        
        # Pixel value display
        pixel_group = QGroupBox('Pixel Information')
        pixel_layout = QGridLayout(pixel_group)
        pixel_layout.addWidget(QLabel('X:'), 0, 0)
        self.pixel_x_label = QLabel('--')
        pixel_layout.addWidget(self.pixel_x_label, 0, 1)
        pixel_layout.addWidget(QLabel('Y:'), 1, 0)
        self.pixel_y_label = QLabel('--')
        pixel_layout.addWidget(self.pixel_y_label, 1, 1)
        pixel_layout.addWidget(QLabel('Value:'), 2, 0)
        self.pixel_value_label = QLabel('--')
        pixel_layout.addWidget(self.pixel_value_label, 2, 1)
        tools_layout.addWidget(pixel_group)
        
        # Manual stretch controls
        stretch_group = QGroupBox('Manual Stretch')
        stretch_layout = QGridLayout(stretch_group)
        
        stretch_layout.addWidget(QLabel('Min:'), 0, 0)
        self.min_spinbox = QDoubleSpinBox()
        self.min_spinbox.setRange(-1e6, 1e6)
        self.min_spinbox.valueChanged.connect(self.manual_stretch)
        stretch_layout.addWidget(self.min_spinbox, 0, 1)
        
        stretch_layout.addWidget(QLabel('Max:'), 1, 0)
        self.max_spinbox = QDoubleSpinBox()
        self.max_spinbox.setRange(-1e6, 1e6)
        self.max_spinbox.valueChanged.connect(self.manual_stretch)
        stretch_layout.addWidget(self.max_spinbox, 1, 1)
        
        self.manual_stretch_cb = QCheckBox('Use Manual Stretch')
        self.manual_stretch_cb.stateChanged.connect(self.update_display)
        stretch_layout.addWidget(self.manual_stretch_cb, 2, 0, 1, 2)
        
        tools_layout.addWidget(stretch_group)
        tools_layout.addStretch()
        
        tab_widget.addTab(tools_tab, 'Tools')
        
        right_layout.addWidget(tab_widget)
        splitter.addWidget(right_widget)
        
        # Set initial splitter proportions
        splitter.setSizes([1000, 400])
        
        # Status bar
        self.statusBar().showMessage('🚀 FITS Viewer starting...')
    
    def load_file_dialog(self):
        """Open file dialog and load FITS file"""
        self.ensure_modules_loaded()
        
        file_path, _ = QFileDialog.getOpenFileName(
            self, 'Open FITS File', '', 'FITS files (*.fits *.fit *.fts);;All files (*.*)')
        if file_path:
            self.load_fits_file(file_path)
    
    def load_fits_file(self, file_path):
        """Load FITS file with progress indication"""
        try:
            self.ensure_modules_loaded()
            self.ensure_matplotlib_ready()
            
            self.statusBar().showMessage(f'Loading {os.path.basename(file_path)}...')
            QApplication.processEvents()
            
            self.fits_file = file_path
            fits, WCS, sigma_clipped_stats, vis = get_astropy()
            
            # Open FITS file
            with fits.open(file_path) as hdul:
                # Populate HDU combo box
                self.hdu_combo.clear()
                for i, hdu in enumerate(hdul):
                    if hasattr(hdu, 'data') and hdu.data is not None:
                        shape = hdu.data.shape if hdu.data.ndim > 0 else '(scalar)'
                        self.hdu_combo.addItem(f'HDU {i}: {type(hdu).__name__} {shape}')
                    else:
                        self.hdu_combo.addItem(f'HDU {i}: {type(hdu).__name__} (no data)')
            
            self.current_hdu = 0
            self.load_hdu_data()
            self.setWindowTitle(f'FITS Viewer - {os.path.basename(file_path)}')
            self.statusBar().showMessage(f'Loaded: {os.path.basename(file_path)}')
            
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Failed to load FITS file:\n{str(e)}')
            self.statusBar().showMessage('Error loading file')
    
    def change_hdu(self, index):
        """Change current HDU"""
        self.current_hdu = index
        self.load_hdu_data()
    
    def load_hdu_data(self):
        """Load data from current HDU"""
        try:
            fits, WCS, sigma_clipped_stats, vis = get_astropy()
            
            with fits.open(self.fits_file) as hdul:
                hdu = hdul[self.current_hdu]
                
                if hdu.data is None:
                    self.statusBar().showMessage('Selected HDU contains no data')
                    return
                
                self.fits_data = hdu.data.copy()
                self.fits_header = hdu.header.copy()
                
                # Handle different data dimensions
                if self.fits_data.ndim > 2:
                    self.fits_data = self.fits_data[0] if self.fits_data.ndim == 3 else self.fits_data[0, 0]
                
                # Try to get WCS information
                try:
                    self.wcs = WCS(self.fits_header)
                except:
                    self.wcs = None
                
                self.update_header_display()
                self.update_statistics()
                self.update_display()
                self.reset_view()
                
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Failed to load HDU data:\n{str(e)}')
    
    def update_header_display(self):
        """Update FITS header display"""
        if self.fits_header:
            header_text = ""
            for card in self.fits_header.cards:
                header_text += f"{card}\n"
            self.header_text.setText(header_text)
    
    def update_statistics(self):
        """Update image statistics and histogram"""
        if self.fits_data is not None:
            np = get_numpy()
            fits, WCS, sigma_clipped_stats, vis = get_astropy()
            
            # Basic statistics
            mean, median, std = sigma_clipped_stats(self.fits_data, sigma=3.0)
            
            stats_text = f"""Image Shape: {self.fits_data.shape}
Data Type: {self.fits_data.dtype}
Min Value: {np.nanmin(self.fits_data):.6f}
Max Value: {np.nanmax(self.fits_data):.6f}
Mean: {mean:.6f}
Median: {median:.6f}
Std Dev: {std:.6f}
"""
            
            # Add WCS info if available
            if self.wcs and self.wcs.has_celestial:
                stats_text += f"\nWCS Information:\n"
                stats_text += f"Coordinate System: {self.wcs.wcs.ctype[0]}, {self.wcs.wcs.ctype[1]}\n"
                if hasattr(self.wcs.wcs, 'cdelt'):
                    stats_text += f"Pixel Scale: {abs(self.wcs.wcs.cdelt[0]*3600):.2f} arcsec/pixel\n"
            
            self.stats_text.setText(stats_text)
            
            # Update histogram
            self.update_histogram()
            
            # Update manual stretch controls
            if not self.manual_stretch_cb.isChecked():
                self.min_spinbox.setValue(np.nanmin(self.fits_data))
                self.max_spinbox.setValue(np.nanmax(self.fits_data))
    
    def update_histogram(self):
        """Update histogram display"""
        if self.fits_data is not None and self.hist_ax is not None:
            np = get_numpy()
            fits, WCS, sigma_clipped_stats, vis = get_astropy()
            
            self.hist_ax.clear()
            
            # Create histogram of non-NaN values
            valid_data = self.fits_data[~np.isnan(self.fits_data)]
            if len(valid_data) > 0:
                # Use sigma clipping for better histogram range
                mean, median, std = sigma_clipped_stats(valid_data, sigma=3.0)
                hist_range = (max(np.nanmin(valid_data), median - 5*std), 
                             min(np.nanmax(valid_data), median + 5*std))
                
                self.hist_ax.hist(valid_data, bins=100, range=hist_range, 
                                alpha=0.7, color='skyblue', edgecolor='black')
                self.hist_ax.set_xlabel('Pixel Value')
                self.hist_ax.set_ylabel('Count')
                self.hist_ax.set_title('Histogram')
                
            self.hist_figure.tight_layout()
            self.hist_canvas.draw()
    
    def update_display(self):
        """Update image display"""
        if self.fits_data is None or self.ax is None:
            return
        
        np = get_numpy()
        fits, WCS, sigma_clipped_stats, vis = get_astropy()
        
        self.ax.clear()
        
        # Get display parameters
        colormap = self.colormap_combo.currentText()
        stretch_name = self.stretch_combo.currentText()
        interval_name = self.interval_combo.currentText()
        
        # Apply stretching and normalization
        if self.manual_stretch_cb.isChecked():
            # Manual stretch
            vmin = self.min_spinbox.value()
            vmax = self.max_spinbox.value()
            norm = vis['ImageNormalize'](vmin=vmin, vmax=vmax, stretch=self.stretches[stretch_name])
        elif self.auto_stretch_cb.isChecked():
            # Auto stretch
            interval = self.intervals[interval_name]
            norm = vis['ImageNormalize'](self.fits_data, interval=interval, stretch=self.stretches[stretch_name])
        else:
            # No stretching
            norm = None
        
        # Display image
        im = self.ax.imshow(self.fits_data, cmap=colormap, norm=norm, origin='lower')
        
        # Add colorbar
        if hasattr(self, 'colorbar'):
            self.colorbar.remove()
        self.colorbar = self.figure.colorbar(im, ax=self.ax)
        
        # Set title
        title = f'HDU {self.current_hdu}'
        if 'OBJECT' in self.fits_header:
            title += f' - {self.fits_header["OBJECT"]}'
        self.ax.set_title(title)
        
        # Add grid
        self.ax.grid(True, alpha=0.3)
        
        self.figure.tight_layout()
        self.canvas.draw()
    
    def manual_stretch(self):
        """Handle manual stretch changes"""
        if self.manual_stretch_cb.isChecked():
            self.update_display()
    
    def zoom(self, factor):
        """Zoom in/out"""
        if self.ax is None:
            return
        
        self.zoom_factor *= factor
        xlim = self.ax.get_xlim()
        ylim = self.ax.get_ylim()
        
        # Calculate center
        center_x = (xlim[0] + xlim[1]) / 2
        center_y = (ylim[0] + ylim[1]) / 2
        
        # Calculate new limits
        width = (xlim[1] - xlim[0]) / factor
        height = (ylim[1] - ylim[0]) / factor
        
        self.ax.set_xlim(center_x - width/2, center_x + width/2)
        self.ax.set_ylim(center_y - height/2, center_y + height/2)
        self.canvas.draw()
    
    def reset_view(self):
        """Reset zoom and pan"""
        if self.fits_data is not None and self.ax is not None:
            self.zoom_factor = 1.0
            self.pan_x = 0
            self.pan_y = 0
            self.ax.set_xlim(0, self.fits_data.shape[1])
            self.ax.set_ylim(0, self.fits_data.shape[0])
            self.canvas.draw()
    
    def on_mouse_move(self, event):
        """Handle mouse movement for pixel inspection"""
        if event.inaxes == self.ax and self.fits_data is not None:
            x, y = int(event.xdata), int(event.ydata)
            if 0 <= x < self.fits_data.shape[1] and 0 <= y < self.fits_data.shape[0]:
                value = self.fits_data[y, x]
                self.pixel_x_label.setText(str(x))
                self.pixel_y_label.setText(str(y))
                self.pixel_value_label.setText(f'{value:.6f}')
                
                # Update status bar
                coord_str = f'X: {x}, Y: {y}, Value: {value:.6f}'
                if self.wcs and self.wcs.has_celestial:
                    try:
                        ra, dec = self.wcs.pixel_to_world_values(x, y)
                        coord_str += f', RA: {ra:.6f}°, Dec: {dec:.6f}°'
                    except:
                        pass
                
                self.statusBar().showMessage(coord_str)
    
    def on_mouse_press(self, event):
        """Handle mouse press for panning"""
        if event.button == 1 and event.inaxes == self.ax:  # Left click
            self.last_pan_point = (event.xdata, event.ydata)
    
    def on_scroll(self, event):
        """Handle scroll wheel for zooming"""
        if event.inaxes == self.ax:
            factor = 1.2 if event.step > 0 else 0.8
            self.zoom(factor)


def main():
    # Suppress Qt debug messages and warnings
    os.environ.setdefault('QT_LOGGING_RULES', '*.debug=false;qt.qpa.*=false;qt.pointer.*=false')
    
    # Set application attributes for better performance and compatibility
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    QApplication.setAttribute(Qt.AA_DisableWindowContextHelpButton, True)
    
    parser = argparse.ArgumentParser(description='FITS File Viewer - Fast Loading')
    parser.add_argument('file', nargs='?', help='FITS file to open')
    parser.add_argument('--debug', action='store_true', help='Enable debug output')
    args = parser.parse_args()
    
    app = QApplication(sys.argv)
    app.setApplicationName('FITS Viewer')
    app.setApplicationVersion('2.0-Fast')
    
    # Suppress Qt warnings unless debug mode is enabled
    if not args.debug:
        # Redirect stderr during Qt/matplotlib initialization
        original_stderr = sys.stderr
        devnull_file = open(os.devnull, 'w')
        
        # Temporarily suppress stderr
        sys.stderr = devnull_file
        
        # Create a custom stderr filter that restores stderr but filters Qt warnings
        class StderrFilter:
            def __init__(self, original):
                self.original = original
                
            def write(self, s):
                # Filter out Qt warnings
                if not any(warning in s for warning in ['QSocketNotifier', 'qt.qpa', 'libpng warning']):
                    self.original.write(s)
                    
            def flush(self):
                self.original.flush()
        
        # Install Qt message handler
        try:
            from PyQt5.QtCore import qInstallMessageHandler
            def qt_message_handler(mode, context, message):
                # Suppress all Qt warnings except critical errors
                if mode == 3:  # QtCriticalMsg only
                    original_stderr.write(f"Qt Critical: {message}\n")
            qInstallMessageHandler(qt_message_handler)
        except:
            pass
        
        # Restore stderr with filter after a brief delay to catch initialization warnings
        QTimer.singleShot(100, lambda: setattr(sys, 'stderr', StderrFilter(original_stderr)))
        QTimer.singleShot(200, lambda: devnull_file.close())
    
    # Measure startup time only in debug mode
    if args.debug:
        start_time = time.time()
    
    # Create viewer - this should be very fast now
    viewer = FITSViewer()
    
    if args.debug:
        startup_time = time.time() - start_time
        print(f"Startup time: {startup_time:.3f} seconds")
    
    # Load file after showing the window if provided
    if args.file:
        # Use QTimer to load file after window is shown for even better perceived performance
        QTimer.singleShot(50, lambda: viewer.load_fits_file(args.file))
    
    try:
        sys.exit(app.exec_())
    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        sys.exit(0)


if __name__ == '__main__':
    main()