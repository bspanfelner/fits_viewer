#!/usr/bin/env python3
"""
FITS File Viewer
A comprehensive viewer for FITS astronomical images with auto-stretching and useful features.
"""

import sys
import os
import argparse

# Import only essential GUI components for fast startup
from PyQt5.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, 
                             QWidget, QPushButton, QLabel, QComboBox, QSlider,
                             QTextEdit, QSplitter, QGroupBox, QGridLayout,
                             QCheckBox, QSpinBox, QDoubleSpinBox, QMessageBox,
                             QFileDialog, QScrollArea, QTabWidget, QProgressBar)
from PyQt5.QtCore import Qt, QTimer, QThread, pyqtSignal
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
        import matplotlib.pyplot as plt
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
        
        # Colormap options (initialize immediately as they're lightweight)
        self.colormaps = ['gray', 'viridis', 'plasma', 'inferno', 'magma', 'hot', 
                         'cool', 'spring', 'summer', 'autumn', 'winter', 'bone',
                         'copper', 'pink', 'jet', 'rainbow', 'turbo']
        
        # Lazy-loaded stretch and interval options
        self.stretches = None
        self.intervals = None
        
        # Initialize UI first (fast)
        self.init_ui()
        
        # Show window early for better perceived performance
        self.show()
        
        # Load heavy modules in background if file provided
        if fits_file:
            self.load_modules_and_file(fits_file)
        else:
            # Load modules when first needed
            pass
    
    def load_modules_and_file(self, fits_file):
        """Load heavy modules and file in background"""
        if not self.modules_loaded:
            self.load_heavy_modules()
        self.load_fits_file(fits_file)
    
    def load_heavy_modules(self):
        """Load heavy modules and initialize stretch/interval options"""
        if self.modules_loaded:
            return
        
        # Show loading message
        self.statusBar().showMessage('Loading modules...')
        QApplication.processEvents()  # Update UI
        
        # Load astropy modules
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
        
        self.modules_loaded = True
        self.statusBar().showMessage('Ready')
    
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
        self.stretch_combo.addItems(list(self.stretches.keys()))
        self.stretch_combo.setCurrentText('Sqrt')
        self.stretch_combo.currentTextChanged.connect(self.update_display)
        controls_layout.addWidget(self.stretch_combo)
        
        controls_layout.addWidget(QLabel('Interval:'))
        self.interval_combo = QComboBox()
        self.interval_combo.addItems(list(self.intervals.keys()))
        self.interval_combo.setCurrentText('ZScale')
        self.interval_combo.currentTextChanged.connect(self.update_display)
        controls_layout.addWidget(self.interval_combo)
        
        self.auto_stretch_cb = QCheckBox('Auto-stretch')
        self.auto_stretch_cb.setChecked(True)
        self.auto_stretch_cb.stateChanged.connect(self.update_display)
        controls_layout.addWidget(self.auto_stretch_cb)
        
        controls_layout.addStretch()
        left_layout.addLayout(controls_layout)
        
        # Matplotlib figure (lazy-loaded)
        self.figure = None
        self.canvas = None
        self.ax = None
        
        # Placeholder widget for matplotlib
        self.plot_widget = QWidget()
        self.plot_widget.setMinimumHeight(400)
        self.plot_layout = QVBoxLayout(self.plot_widget)
        
        # Loading label
        self.loading_label = QLabel('Click "Load FITS File" to start')
        self.loading_label.setAlignment(Qt.AlignCenter)
        self.loading_label.setStyleSheet('QLabel { color: gray; font-size: 14px; }')
        self.plot_layout.addWidget(self.loading_label)
        
        left_layout.addWidget(self.plot_widget)
        
        # Zoom and pan controls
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
        left_layout.addWidget(QWidget())  # Spacer
        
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
        
        # Histogram (lazy-loaded)
        self.hist_figure = None
        self.hist_canvas = None
        self.hist_ax = None
        
        # Placeholder for histogram
        self.hist_widget = QWidget()
        self.hist_widget.setMinimumHeight(200)
        self.hist_layout = QVBoxLayout(self.hist_widget)
        self.hist_placeholder = QLabel('Histogram will appear here')
        self.hist_placeholder.setAlignment(Qt.AlignCenter)
        self.hist_placeholder.setStyleSheet('QLabel { color: gray; }')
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
        self.statusBar().showMessage('Ready to load FITS file')
    
    def ensure_matplotlib_ready(self):
        """Create matplotlib figures if not already created"""
        if self.figure is None:
            plt, Figure, FigureCanvas = get_matplotlib()
            
            # Create main figure
            self.figure = Figure(figsize=(10, 8))
            self.canvas = FigureCanvas(self.figure)
            self.ax = self.figure.add_subplot(111)
            
            # Replace placeholder
            self.plot_layout.removeWidget(self.loading_label)
            self.loading_label.deleteLater()
            self.plot_layout.addWidget(self.canvas)
            
            # Create histogram figure
            self.hist_figure = Figure(figsize=(4, 3))
            self.hist_canvas = FigureCanvas(self.hist_figure)
            self.hist_ax = self.hist_figure.add_subplot(111)
            
            # Replace histogram placeholder
            self.hist_layout.removeWidget(self.hist_placeholder)
            self.hist_placeholder.deleteLater()
            self.hist_layout.addWidget(self.hist_canvas)
            
            # Connect mouse events
            self.canvas.mpl_connect('motion_notify_event', self.on_mouse_move)
            self.canvas.mpl_connect('button_press_event', self.on_mouse_press)
            self.canvas.mpl_connect('scroll_event', self.on_scroll)
    
    def load_file_dialog(self):
        # Ensure modules are loaded when user tries to open a file
        if not self.modules_loaded:
            self.load_heavy_modules()
        
        file_path, _ = QFileDialog.getOpenFileName(
            self, 'Open FITS File', '', 'FITS files (*.fits *.fit *.fts);;All files (*.*)')
        if file_path:
            self.load_fits_file(file_path)
    
    def load_fits_file(self, file_path):
        try:
            # Ensure modules are loaded
            if not self.modules_loaded:
                self.load_heavy_modules()
            
            # Ensure matplotlib is ready
            self.ensure_matplotlib_ready()
            
            self.fits_file = file_path
            
            # Get astropy modules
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
            self.statusBar().showMessage(f'Loaded: {file_path}')
            
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Failed to load FITS file:\n{str(e)}')
    
    def change_hdu(self, index):
        self.current_hdu = index
        self.load_hdu_data()
    
    def load_hdu_data(self):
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
                    # Take first slice if 3D or higher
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
        if self.fits_header:
            header_text = ""
            for card in self.fits_header.cards:
                header_text += f"{card}\n"
            self.header_text.setText(header_text)
    
    def update_statistics(self):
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
        if self.manual_stretch_cb.isChecked():
            self.update_display()
    
    def zoom(self, factor):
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
        if self.fits_data is not None:
            self.zoom_factor = 1.0
            self.pan_x = 0
            self.pan_y = 0
            self.ax.set_xlim(0, self.fits_data.shape[1])
            self.ax.set_ylim(0, self.fits_data.shape[0])
            self.canvas.draw()
    
    def on_mouse_move(self, event):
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
        if event.button == 1 and event.inaxes == self.ax:  # Left click
            self.last_pan_point = (event.xdata, event.ydata)
    
    def on_scroll(self, event):
        if event.inaxes == self.ax:
            factor = 1.2 if event.step > 0 else 0.8
            self.zoom(factor)


def main():
    # Set application attributes for better performance
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    
    parser = argparse.ArgumentParser(description='FITS File Viewer')
    parser.add_argument('file', nargs='?', help='FITS file to open')
    args = parser.parse_args()
    
    app = QApplication(sys.argv)
    app.setApplicationName('FITS Viewer')
    
    # Create viewer and show it immediately for fast startup
    viewer = FITSViewer()
    
    # Load file after showing the window if provided
    if args.file:
        # Use QTimer to load file after window is shown
        QTimer.singleShot(100, lambda: viewer.load_modules_and_file(args.file))
    
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()