#!/usr/bin/env python3
"""
FITS Viewer - Clean Version ohne Qt Warnungen
Diese Version löst das Threading-Problem durch korrektes matplotlib Setup
"""

import sys
import os
import warnings

# Suppress all warnings initially
warnings.filterwarnings('ignore')
os.environ['QT_LOGGING_RULES'] = '*.debug=false'

# Set matplotlib backend BEFORE any Qt imports
import matplotlib
matplotlib.use('Qt5Agg')

# Now import Qt
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

# Import other modules normally
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from astropy.io import fits
from astropy.wcs import WCS
from astropy.stats import sigma_clipped_stats
from astropy.visualization import *

import argparse
import time


class FITSViewer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.fits_data = None
        self.fits_header = None
        self.wcs = None
        self.current_hdu = 0
        
        # Colormap and processing options
        self.colormaps = ['gray', 'viridis', 'plasma', 'inferno', 'magma', 'hot', 
                         'cool', 'spring', 'summer', 'autumn', 'winter', 'bone',
                         'copper', 'pink', 'jet', 'rainbow', 'turbo']
        
        self.stretches = {
            'Linear': LinearStretch(),
            'Sqrt': SqrtStretch(),
            'Log': LogStretch(),
            'Power': PowerStretch(2.0),
            'Asinh': AsinhStretch()
        }
        
        self.intervals = {
            'ZScale': ZScaleInterval(),
            'MinMax': MinMaxInterval(),
            '99%': PercentileInterval(99),
            '99.5%': PercentileInterval(99.5),
            '99.9%': PercentileInterval(99.9),
            '95%': PercentileInterval(95)
        }
        
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle('FITS Viewer - Clean')
        self.setGeometry(100, 100, 1400, 900)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        
        # Splitter
        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)
        
        # Left panel
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        
        # Controls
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
        
        # Matplotlib figure
        self.figure = Figure(figsize=(10, 8))
        self.canvas = FigureCanvas(self.figure)
        self.ax = self.figure.add_subplot(111)
        left_layout.addWidget(self.canvas)
        
        # Zoom controls
        zoom_layout = QHBoxLayout()
        zoom_layout.addWidget(QPushButton('Zoom In', clicked=lambda: self.zoom(1.2)))
        zoom_layout.addWidget(QPushButton('Zoom Out', clicked=lambda: self.zoom(0.8)))
        zoom_layout.addWidget(QPushButton('Reset View', clicked=self.reset_view))
        zoom_layout.addStretch()
        left_layout.addLayout(zoom_layout)
        
        splitter.addWidget(left_widget)
        
        # Right panel
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        
        # Tabs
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
        
        # Histogram
        self.hist_figure = Figure(figsize=(4, 3))
        self.hist_canvas = FigureCanvas(self.hist_figure)
        self.hist_ax = self.hist_figure.add_subplot(111)
        stats_layout.addWidget(QLabel('Histogram:'))
        stats_layout.addWidget(self.hist_canvas)
        
        tab_widget.addTab(stats_tab, 'Statistics')
        
        # Tools tab
        tools_tab = QWidget()
        tools_layout = QVBoxLayout(tools_tab)
        
        # Pixel info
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
        
        # Manual stretch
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
        
        # Set splitter proportions
        splitter.setSizes([1000, 400])
        
        # Connect mouse events
        self.canvas.mpl_connect('motion_notify_event', self.on_mouse_move)
        self.canvas.mpl_connect('button_press_event', self.on_mouse_press)
        self.canvas.mpl_connect('scroll_event', self.on_scroll)
        
        # Status bar
        self.statusBar().showMessage('Ready to load FITS files')
    
    def load_file_dialog(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, 'Open FITS File', '', 'FITS files (*.fits *.fit *.fts);;All files (*.*)')
        if file_path:
            self.load_fits_file(file_path)
    
    def load_fits_file(self, file_path):
        try:
            self.statusBar().showMessage(f'Loading {os.path.basename(file_path)}...')
            QApplication.processEvents()
            
            # Open FITS file
            with fits.open(file_path) as hdul:
                self.hdu_combo.clear()
                for i, hdu in enumerate(hdul):
                    if hasattr(hdu, 'data') and hdu.data is not None:
                        shape = hdu.data.shape if hdu.data.ndim > 0 else '(scalar)'
                        self.hdu_combo.addItem(f'HDU {i}: {type(hdu).__name__} {shape}')
                    else:
                        self.hdu_combo.addItem(f'HDU {i}: {type(hdu).__name__} (no data)')
            
            self.fits_file = file_path
            self.current_hdu = 0
            self.load_hdu_data()
            self.setWindowTitle(f'FITS Viewer - {os.path.basename(file_path)}')
            self.statusBar().showMessage(f'Loaded: {os.path.basename(file_path)}')
            
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Failed to load FITS file:\n{str(e)}')
            self.statusBar().showMessage('Error loading file')
    
    def change_hdu(self, index):
        self.current_hdu = index
        self.load_hdu_data()
    
    def load_hdu_data(self):
        try:
            with fits.open(self.fits_file) as hdul:
                hdu = hdul[self.current_hdu]
                
                if hdu.data is None:
                    self.statusBar().showMessage('Selected HDU contains no data')
                    return
                
                self.fits_data = hdu.data.copy()
                self.fits_header = hdu.header.copy()
                
                # Handle dimensions
                if self.fits_data.ndim > 2:
                    self.fits_data = self.fits_data[0] if self.fits_data.ndim == 3 else self.fits_data[0, 0]
                
                # WCS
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
            mean, median, std = sigma_clipped_stats(self.fits_data, sigma=3.0)
            
            stats_text = f"""Image Shape: {self.fits_data.shape}
Data Type: {self.fits_data.dtype}
Min Value: {np.nanmin(self.fits_data):.6f}
Max Value: {np.nanmax(self.fits_data):.6f}
Mean: {mean:.6f}
Median: {median:.6f}
Std Dev: {std:.6f}
"""
            
            if self.wcs and self.wcs.has_celestial:
                stats_text += f"\nWCS Information:\n"
                stats_text += f"Coordinate System: {self.wcs.wcs.ctype[0]}, {self.wcs.wcs.ctype[1]}\n"
                if hasattr(self.wcs.wcs, 'cdelt'):
                    stats_text += f"Pixel Scale: {abs(self.wcs.wcs.cdelt[0]*3600):.2f} arcsec/pixel\n"
            
            self.stats_text.setText(stats_text)
            self.update_histogram()
            
            if not self.manual_stretch_cb.isChecked():
                self.min_spinbox.setValue(np.nanmin(self.fits_data))
                self.max_spinbox.setValue(np.nanmax(self.fits_data))
    
    def update_histogram(self):
        if self.fits_data is not None:
            self.hist_ax.clear()
            
            valid_data = self.fits_data[~np.isnan(self.fits_data)]
            if len(valid_data) > 0:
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
        if self.fits_data is None:
            return
        
        self.ax.clear()
        
        colormap = self.colormap_combo.currentText()
        stretch_name = self.stretch_combo.currentText()
        interval_name = self.interval_combo.currentText()
        
        if self.manual_stretch_cb.isChecked():
            vmin = self.min_spinbox.value()
            vmax = self.max_spinbox.value()
            norm = ImageNormalize(vmin=vmin, vmax=vmax, stretch=self.stretches[stretch_name])
        elif self.auto_stretch_cb.isChecked():
            interval = self.intervals[interval_name]
            norm = ImageNormalize(self.fits_data, interval=interval, stretch=self.stretches[stretch_name])
        else:
            norm = None
        
        im = self.ax.imshow(self.fits_data, cmap=colormap, norm=norm, origin='lower')
        
        if hasattr(self, 'colorbar'):
            self.colorbar.remove()
        self.colorbar = self.figure.colorbar(im, ax=self.ax)
        
        title = f'HDU {self.current_hdu}'
        if 'OBJECT' in self.fits_header:
            title += f' - {self.fits_header["OBJECT"]}'
        self.ax.set_title(title)
        
        self.ax.grid(True, alpha=0.3)
        self.figure.tight_layout()
        self.canvas.draw()
    
    def manual_stretch(self):
        if self.manual_stretch_cb.isChecked():
            self.update_display()
    
    def zoom(self, factor):
        if self.ax is None:
            return
        
        xlim = self.ax.get_xlim()
        ylim = self.ax.get_ylim()
        
        center_x = (xlim[0] + xlim[1]) / 2
        center_y = (ylim[0] + ylim[1]) / 2
        
        width = (xlim[1] - xlim[0]) / factor
        height = (ylim[1] - ylim[0]) / factor
        
        self.ax.set_xlim(center_x - width/2, center_x + width/2)
        self.ax.set_ylim(center_y - height/2, center_y + height/2)
        self.canvas.draw()
    
    def reset_view(self):
        if self.fits_data is not None:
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
                
                coord_str = f'X: {x}, Y: {y}, Value: {value:.6f}'
                if self.wcs and self.wcs.has_celestial:
                    try:
                        ra, dec = self.wcs.pixel_to_world_values(x, y)
                        coord_str += f', RA: {ra:.6f}°, Dec: {dec:.6f}°'
                    except:
                        pass
                
                self.statusBar().showMessage(coord_str)
    
    def on_mouse_press(self, event):
        if event.button == 1 and event.inaxes == self.ax:
            self.last_pan_point = (event.xdata, event.ydata)
    
    def on_scroll(self, event):
        if event.inaxes == self.ax:
            factor = 1.2 if event.step > 0 else 0.8
            self.zoom(factor)


def main():
    # Suppress Qt debug output
    os.environ['QT_LOGGING_RULES'] = '*.debug=false'
    
    parser = argparse.ArgumentParser(description='FITS File Viewer - Clean Version')
    parser.add_argument('file', nargs='?', help='FITS file to open')
    args = parser.parse_args()
    
    app = QApplication(sys.argv)
    app.setApplicationName('FITS Viewer Clean')
    
    viewer = FITSViewer()
    viewer.show()
    
    if args.file:
        QTimer.singleShot(100, lambda: viewer.load_fits_file(args.file))
    
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()