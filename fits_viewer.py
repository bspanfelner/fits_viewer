#!/usr/bin/env python3
"""
FITS Viewer v2.0.1 - Enhanced Navigation
Mit File Browser Panel, Enhanced Navigation und intelligenter Ordner-Erkennung
Bugfix: Safe colorbar removal to prevent KeyError crashes
"""

import sys
import os
import warnings
import json
from pathlib import Path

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
        self.fits_file = None
        
        # Ordner-Navigation
        self.current_folder = None
        self.folder_files = []
        self.current_file_index = -1
        
        # File Browser State
        self.file_list_widget = None
        self.search_field = None
        self.sort_mode = 'name'  # 'name', 'date', 'size'
        
        # Colorbar reference
        self.colorbar = None
        
        # Display state
        self.initial_display_done = False
        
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
    
    def create_menu_bar(self):
        """Erstellt die Menüleiste mit Datei-Operationen"""
        menubar = self.menuBar()
        
        # Datei-Menü
        file_menu = menubar.addMenu('&Datei')
        
        # Einzelne Datei öffnen
        open_file_action = QAction('Datei öffnen...', self)
        open_file_action.setShortcut('Ctrl+O')
        open_file_action.setStatusTip('Einzelne FITS-Datei öffnen')
        open_file_action.triggered.connect(self.load_file_dialog)
        file_menu.addAction(open_file_action)
        
        # Ordner öffnen
        open_folder_action = QAction('Ordner öffnen...', self)
        open_folder_action.setShortcut('Ctrl+Shift+O')
        open_folder_action.setStatusTip('Ordner mit FITS-Dateien öffnen')
        open_folder_action.triggered.connect(self.load_folder_dialog)
        file_menu.addAction(open_folder_action)
        
        file_menu.addSeparator()
        
        # Nächste/Vorherige Datei (wenn Ordner geladen)
        self.prev_file_action = QAction('← Vorherige Datei', self)
        self.prev_file_action.setShortcut('Left')
        self.prev_file_action.setEnabled(False)
        self.prev_file_action.triggered.connect(self.load_previous_file)
        file_menu.addAction(self.prev_file_action)
        
        self.next_file_action = QAction('Nächste Datei →', self)
        self.next_file_action.setShortcut('Right')
        self.next_file_action.setEnabled(False)
        self.next_file_action.triggered.connect(self.load_next_file)
        file_menu.addAction(self.next_file_action)
        
        file_menu.addSeparator()
        
        # Beenden
        exit_action = QAction('Beenden', self)
        exit_action.setShortcut('Ctrl+Q')
        exit_action.setStatusTip('Anwendung beenden')
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Ansicht-Menü
        view_menu = menubar.addMenu('&Ansicht')
        
        # Zoom-Aktionen
        zoom_in_action = QAction('Vergrößern', self)
        zoom_in_action.setShortcut('Ctrl++')
        zoom_in_action.triggered.connect(lambda: self.zoom(1.2))
        view_menu.addAction(zoom_in_action)
        
        zoom_out_action = QAction('Verkleinern', self)
        zoom_out_action.setShortcut('Ctrl+-')
        zoom_out_action.triggered.connect(lambda: self.zoom(0.8))
        view_menu.addAction(zoom_out_action)
        
        reset_view_action = QAction('Ansicht zurücksetzen', self)
        reset_view_action.setShortcut('Ctrl+0')
        reset_view_action.triggered.connect(self.reset_view)
        view_menu.addAction(reset_view_action)
        
        # Hilfe-Menü
        help_menu = menubar.addMenu('&Hilfe')
        
        about_action = QAction('Über FITS Viewer', self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
        
        shortcuts_action = QAction('Tastaturkürzel', self)
        shortcuts_action.setShortcut('F1')
        shortcuts_action.triggered.connect(self.show_shortcuts)
        help_menu.addAction(shortcuts_action)
    
    def create_file_browser(self):
        """Erstellt das File Browser Panel (linke Seitenleiste)"""
        browser = QWidget()
        layout = QVBoxLayout(browser)
        layout.setContentsMargins(5, 5, 5, 5)
        
        # Header mit Ordner-Info
        header_layout = QHBoxLayout()
        header_label = QLabel('📁 File Browser')
        header_label.setStyleSheet('font-weight: bold; font-size: 12pt;')
        header_layout.addWidget(header_label)
        
        # Ordner neu laden Button
        reload_btn = QPushButton('🔄')
        reload_btn.setMaximumWidth(30)
        reload_btn.setToolTip('Ordner neu laden (F5)')
        reload_btn.clicked.connect(self.reload_folder)
        header_layout.addWidget(reload_btn)
        layout.addLayout(header_layout)
        
        # Aktueller Ordner Pfad
        self.folder_path_label = QLabel('Kein Ordner geladen')
        self.folder_path_label.setWordWrap(True)
        self.folder_path_label.setStyleSheet('color: gray; font-size: 9pt;')
        layout.addWidget(self.folder_path_label)
        
        # Suchfeld
        search_layout = QHBoxLayout()
        search_layout.addWidget(QLabel('🔍'))
        self.search_field = QLineEdit()
        self.search_field.setPlaceholderText('Suche...')
        self.search_field.textChanged.connect(self.filter_file_list)
        search_layout.addWidget(self.search_field)
        layout.addLayout(search_layout)
        
        # Datei-Counter
        self.file_count_label = QLabel('0 Dateien')
        self.file_count_label.setStyleSheet('font-size: 9pt; color: #666;')
        layout.addWidget(self.file_count_label)
        
        # Sortier-Optionen
        sort_group = QGroupBox('Sortierung')
        sort_layout = QHBoxLayout(sort_group)
        sort_layout.setContentsMargins(5, 5, 5, 5)
        
        self.sort_name_rb = QRadioButton('Name')
        self.sort_name_rb.setChecked(True)
        self.sort_name_rb.toggled.connect(lambda: self.change_sort_mode('name'))
        sort_layout.addWidget(self.sort_name_rb)
        
        self.sort_date_rb = QRadioButton('Datum')
        self.sort_date_rb.toggled.connect(lambda: self.change_sort_mode('date'))
        sort_layout.addWidget(self.sort_date_rb)
        
        self.sort_size_rb = QRadioButton('Größe')
        self.sort_size_rb.toggled.connect(lambda: self.change_sort_mode('size'))
        sort_layout.addWidget(self.sort_size_rb)
        
        layout.addWidget(sort_group)
        
        # Dateiliste
        self.file_list_widget = QListWidget()
        self.file_list_widget.itemClicked.connect(self.on_file_list_click)
        self.file_list_widget.setAlternatingRowColors(True)
        layout.addWidget(self.file_list_widget)
        
        # Navigation Buttons (Unten)
        nav_layout = QHBoxLayout()
        
        self.first_btn = QPushButton('⏮')
        self.first_btn.setToolTip('Erste Datei (Home)')
        self.first_btn.clicked.connect(self.load_first_file)
        self.first_btn.setEnabled(False)
        nav_layout.addWidget(self.first_btn)
        
        self.prev_btn = QPushButton('◄')
        self.prev_btn.setToolTip('Vorherige (←)')
        self.prev_btn.clicked.connect(self.load_previous_file)
        self.prev_btn.setEnabled(False)
        nav_layout.addWidget(self.prev_btn)
        
        self.position_label = QLabel('--/--')
        self.position_label.setAlignment(Qt.AlignCenter)
        self.position_label.setStyleSheet('font-weight: bold;')
        nav_layout.addWidget(self.position_label)
        
        self.next_btn = QPushButton('►')
        self.next_btn.setToolTip('Nächste (→)')
        self.next_btn.clicked.connect(self.load_next_file)
        self.next_btn.setEnabled(False)
        nav_layout.addWidget(self.next_btn)
        
        self.last_btn = QPushButton('⏭')
        self.last_btn.setToolTip('Letzte Datei (End)')
        self.last_btn.clicked.connect(self.load_last_file)
        self.last_btn.setEnabled(False)
        nav_layout.addWidget(self.last_btn)
        
        layout.addLayout(nav_layout)
        
        # Jump-to Button
        jump_btn = QPushButton('Springe zu Datei... (Ctrl+G)')
        jump_btn.clicked.connect(self.jump_to_file_dialog)
        layout.addWidget(jump_btn)
        
        browser.setMinimumWidth(250)
        browser.setMaximumWidth(400)
        
        return browser
    
    def init_ui(self):
        self.setWindowTitle('FITS Viewer v2.0')
        self.setGeometry(100, 100, 1600, 900)
        
        # Create menu bar
        self.create_menu_bar()
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        
        # Main Splitter (File Browser | Viewer | Info Panel)
        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)
        
        # === LEFT: File Browser Panel ===
        self.file_browser = self.create_file_browser()
        splitter.addWidget(self.file_browser)
        
        # === CENTER: Viewer panel ===
        center_widget = QWidget()
        center_layout = QVBoxLayout(center_widget)
        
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
        center_layout.addLayout(controls_layout)
        
        # Matplotlib figure
        self.figure = Figure(figsize=(10, 8))
        self.canvas = FigureCanvas(self.figure)
        self.ax = self.figure.add_subplot(111)
        center_layout.addWidget(self.canvas)
        
        # Navigation Bar (unten)
        nav_bar = self.create_navigation_bar()
        center_layout.addWidget(nav_bar)
        
        # Zoom controls
        zoom_layout = QHBoxLayout()
        zoom_layout.addWidget(QPushButton('Zoom In', clicked=lambda: self.zoom(1.2)))
        zoom_layout.addWidget(QPushButton('Zoom Out', clicked=lambda: self.zoom(0.8)))
        zoom_layout.addWidget(QPushButton('Reset View', clicked=self.reset_view))
        zoom_layout.addStretch()
        center_layout.addLayout(zoom_layout)
        
        splitter.addWidget(center_widget)
        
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
        
        # Set splitter proportions: File Browser | Viewer | Info
        splitter.setSizes([300, 900, 400])
        
        # Connect mouse events
        self.canvas.mpl_connect('motion_notify_event', self.on_mouse_move)
        self.canvas.mpl_connect('button_press_event', self.on_mouse_press)
        self.canvas.mpl_connect('scroll_event', self.on_scroll)
        
        # Status bar
        self.statusBar().showMessage('Ready to load FITS files | Tip: Ctrl+Shift+O für Ordner öffnen')
    
    def create_navigation_bar(self):
        """Erstellt die untere Navigationsleiste mit Progress Bar"""
        nav_widget = QWidget()
        nav_layout = QVBoxLayout(nav_widget)
        nav_layout.setContentsMargins(0, 5, 0, 0)
        
        # Progress Bar (klickbar für Jump)
        self.progress_bar = QProgressBar()
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setMaximumHeight(10)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #ccc;
                border-radius: 3px;
                background-color: #f0f0f0;
            }
            QProgressBar::chunk {
                background-color: #4CAF50;
                border-radius: 3px;
            }
        """)
        self.progress_bar.mousePressEvent = self.on_progress_bar_click
        nav_layout.addWidget(self.progress_bar)
        
        # File Info Label
        self.nav_file_label = QLabel('Keine Datei geladen')
        self.nav_file_label.setAlignment(Qt.AlignCenter)
        self.nav_file_label.setStyleSheet('font-size: 10pt; padding: 5px;')
        nav_layout.addWidget(self.nav_file_label)
        
        return nav_widget
    
    def load_file_dialog(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, 'Open FITS File', '', 'FITS files (*.fits *.fit *.fts);;All files (*.*)')
        if file_path:
            self.load_fits_file(file_path)
            # Auto-Ordner-Erkennung
            self.check_auto_load_folder(file_path)
    
    def load_fits_file(self, file_path):
        try:
            self.statusBar().showMessage(f'Loading {os.path.basename(file_path)}...')
            QApplication.processEvents()
            # Assign early so any UI signals won't hit None
            self.fits_file = file_path
            
            # Wenn Datei nicht aus aktuellem Ordner-Set kommt, aktualisiere Index
            if self.folder_files and file_path in self.folder_files:
                self.current_file_index = self.folder_files.index(file_path)
            
            # Open FITS file
            self.hdu_combo.blockSignals(True)
            self.hdu_combo.clear()
            try:
                with fits.open(file_path) as hdul:
                    for i, hdu in enumerate(hdul):
                        if hasattr(hdu, 'data') and hdu.data is not None:
                            shape = hdu.data.shape if getattr(hdu.data, 'ndim', 0) > 0 else '(scalar)'
                            self.hdu_combo.addItem(f'HDU {i}: {type(hdu).__name__} {shape}')
                        else:
                            self.hdu_combo.addItem(f'HDU {i}: {type(hdu).__name__} (no data)')
            finally:
                # Ensure signals are re-enabled
                self.hdu_combo.blockSignals(False)
            # Ensure a valid selection
            if self.hdu_combo.count() > 0:
                self.hdu_combo.setCurrentIndex(0)
            
            self.current_hdu = 0
            self.load_hdu_data()
            
            # Aktualisiere Titel und Navigation
            if self.folder_files:
                self.update_navigation_buttons()
            else:
                self.setWindowTitle(f'FITS Viewer - {os.path.basename(file_path)}')
            
            self.statusBar().showMessage(f'Loaded: {os.path.basename(file_path)}')
            
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Failed to load FITS file:\n{str(e)}')
            self.statusBar().showMessage('Error loading file')
    
    def change_hdu(self, index):
        if self.fits_file is None:
            return
        self.current_hdu = index
        self.load_hdu_data()
    
    def load_hdu_data(self):
        try:
            if not self.fits_file:
                self.statusBar().showMessage('No FITS file loaded')
                return
            with fits.open(self.fits_file) as hdul:
                if self.current_hdu < 0 or self.current_hdu >= len(hdul):
                    self.statusBar().showMessage('Invalid HDU index')
                    return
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
                
                # Neues Bild geladen - erlaube tight_layout beim ersten Display
                self.initial_display_done = False
                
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
        
        # Speichere aktuelle View-Grenzen (Zoom-Level) vor dem clear()
        saved_xlim = None
        saved_ylim = None
        if self.ax.has_data():
            saved_xlim = self.ax.get_xlim()
            saved_ylim = self.ax.get_ylim()
        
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
        
        title = f'HDU {self.current_hdu}'
        if 'OBJECT' in self.fits_header:
            title += f' - {self.fits_header["OBJECT"]}'
        self.ax.set_title(title)
        
        self.ax.grid(True, alpha=0.3)
        
        # tight_layout nur beim ersten Mal aufrufen, danach würde es die View zurücksetzen
        if not self.initial_display_done:
            self.figure.tight_layout()
            self.initial_display_done = True
        
        # Colorbar: Update statt neu erstellen (behält Position und Größe bei)
        if hasattr(self, 'colorbar') and self.colorbar is not None:
            # Update bestehende colorbar mit neuen Daten
            try:
                self.colorbar.update_normal(im)
            except (AttributeError, ValueError):
                # Fallback: colorbar neu erstellen wenn update fehlschlägt
                try:
                    self.colorbar.remove()
                except:
                    pass
                self.colorbar = self.figure.colorbar(im, ax=self.ax)
        else:
            # Erste colorbar erstellen
            self.colorbar = self.figure.colorbar(im, ax=self.ax)
        
        # Stelle gespeicherte View-Grenzen wieder her (behält Zoom bei)
        if saved_xlim is not None and saved_ylim is not None:
            self.ax.set_xlim(saved_xlim)
            self.ax.set_ylim(saved_ylim)
        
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
    
    def load_folder_dialog(self):
        """Öffnet einen Dialog zum Auswählen eines Ordners mit FITS-Dateien"""
        folder_path = QFileDialog.getExistingDirectory(
            self, 'Ordner mit FITS-Dateien auswählen', '')
        
        if folder_path:
            self.load_folder(folder_path)
    
    def load_folder(self, folder_path):
        """Lädt alle FITS-Dateien aus einem Ordner"""
        try:
            self.current_folder = folder_path
            
            # Finde alle FITS-Dateien im Ordner
            fits_extensions = ('.fits', '.fit', '.fts', '.FITS', '.FIT', '.FTS')
            all_files = []
            
            for filename in os.listdir(folder_path):
                if filename.endswith(fits_extensions):
                    full_path = os.path.join(folder_path, filename)
                    all_files.append(full_path)
            
            if not all_files:
                QMessageBox.information(
                    self, 'Keine FITS-Dateien', 
                    f'Im Ordner "{os.path.basename(folder_path)}" wurden keine FITS-Dateien gefunden.')
                return
            
            # Sortiere alphabetisch (initial)
            self.folder_files = sorted(all_files)
            self.current_file_index = 0
            
            # Update File Browser
            self.update_file_list()
            
            # Lade erste Datei
            self.load_fits_file(self.folder_files[0])
            
            # Aktiviere Navigation
            self.update_navigation_buttons()
            
            # Statusmeldung
            self.statusBar().showMessage(
                f'✅ Ordner geladen: {len(self.folder_files)} FITS-Dateien | Nutze ← → für Navigation')
            
        except Exception as e:
            QMessageBox.critical(self, 'Fehler', f'Fehler beim Laden des Ordners:\n{str(e)}')
    
    def load_next_file(self):
        """Lädt die nächste Datei im aktuellen Ordner"""
        if not self.folder_files or self.current_file_index >= len(self.folder_files) - 1:
            return
        
        self.current_file_index += 1
        self.load_fits_file(self.folder_files[self.current_file_index])
        self.update_navigation_buttons()
    
    def load_previous_file(self):
        """Lädt die vorherige Datei im aktuellen Ordner"""
        if not self.folder_files or self.current_file_index <= 0:
            return
        
        self.current_file_index -= 1
        self.load_fits_file(self.folder_files[self.current_file_index])
        self.update_navigation_buttons()
    
    def update_navigation_buttons(self):
        """Aktualisiert den Zustand der Navigations-Buttons"""
        has_folder = bool(self.folder_files)
        
        # Menü-Actions
        self.prev_file_action.setEnabled(has_folder and self.current_file_index > 0)
        self.next_file_action.setEnabled(has_folder and self.current_file_index < len(self.folder_files) - 1)
        
        # File Browser Navigation Buttons
        if hasattr(self, 'first_btn'):
            self.first_btn.setEnabled(has_folder and self.current_file_index > 0)
            self.prev_btn.setEnabled(has_folder and self.current_file_index > 0)
            self.next_btn.setEnabled(has_folder and self.current_file_index < len(self.folder_files) - 1)
            self.last_btn.setEnabled(has_folder and self.current_file_index < len(self.folder_files) - 1)
        
        # Position Label
        if has_folder and hasattr(self, 'position_label'):
            self.position_label.setText(f'{self.current_file_index + 1}/{len(self.folder_files)}')
        
        # Progress Bar
        if has_folder and hasattr(self, 'progress_bar'):
            progress = int((self.current_file_index + 1) / len(self.folder_files) * 100)
            self.progress_bar.setValue(progress)
        
        # Navigation File Label
        if has_folder and hasattr(self, 'nav_file_label'):
            filename = os.path.basename(self.folder_files[self.current_file_index])
            self.nav_file_label.setText(f'📁 {self.current_file_index + 1}/{len(self.folder_files)}: {filename}')
        
        # File List Selection
        if has_folder and hasattr(self, 'file_list_widget'):
            self.update_file_list()
        
        # Window Title
        if has_folder:
            filename = os.path.basename(self.folder_files[self.current_file_index])
            position_text = f'Datei {self.current_file_index + 1}/{len(self.folder_files)}: {filename}'
            self.setWindowTitle(f'FITS Viewer v2.0 - {position_text}')
        else:
            self.setWindowTitle('FITS Viewer v2.0')
    
    def update_file_list(self):
        """Aktualisiert die Dateiliste im File Browser"""
        if not hasattr(self, 'file_list_widget') or not self.folder_files:
            return
        
        self.file_list_widget.clear()
        
        # Filter anwenden
        search_text = self.search_field.text().lower() if self.search_field else ''
        
        # Sortierung vorbereiten
        files_with_info = []
        for filepath in self.folder_files:
            filename = os.path.basename(filepath)
            if search_text and search_text not in filename.lower():
                continue
            
            # Hole Datei-Infos für Sortierung
            try:
                stat = os.stat(filepath)
                files_with_info.append({
                    'path': filepath,
                    'name': filename,
                    'size': stat.st_size,
                    'date': stat.st_mtime
                })
            except:
                files_with_info.append({
                    'path': filepath,
                    'name': filename,
                    'size': 0,
                    'date': 0
                })
        
        # Sortieren
        if self.sort_mode == 'name':
            files_with_info.sort(key=lambda x: x['name'].lower())
        elif self.sort_mode == 'date':
            files_with_info.sort(key=lambda x: x['date'], reverse=True)
        elif self.sort_mode == 'size':
            files_with_info.sort(key=lambda x: x['size'], reverse=True)
        
        # Liste füllen
        for file_info in files_with_info:
            filepath = file_info['path']
            filename = file_info['name']
            
            item = QListWidgetItem(f'📄 {filename}')
            item.setData(Qt.UserRole, filepath)
            
            # Aktuelle Datei markieren
            if self.fits_file and filepath == self.fits_file:
                item.setBackground(QColor(200, 230, 255))
                item.setText(f'✓ {filename}')
                font = item.font()
                font.setBold(True)
                item.setFont(font)
            
            self.file_list_widget.addItem(item)
        
        # Scroll zur aktuellen Datei
        if self.fits_file:
            for i in range(self.file_list_widget.count()):
                item = self.file_list_widget.item(i)
                if item.data(Qt.UserRole) == self.fits_file:
                    self.file_list_widget.scrollToItem(item)
                    break
        
        # Update File Counter
        if hasattr(self, 'file_count_label'):
            total = len(self.folder_files)
            shown = self.file_list_widget.count()
            if shown < total:
                self.file_count_label.setText(f'{shown} von {total} Dateien (gefiltert)')
            else:
                self.file_count_label.setText(f'{total} Dateien')
        
        # Update Folder Path Label
        if hasattr(self, 'folder_path_label') and self.current_folder:
            self.folder_path_label.setText(self.current_folder)
    
    # === NEUE NAVIGATION METHODEN ===
    
    def load_first_file(self):
        """Lädt die erste Datei im Ordner"""
        if not self.folder_files:
            return
        self.current_file_index = 0
        self.load_fits_file(self.folder_files[self.current_file_index])
        self.update_navigation_buttons()
    
    def load_last_file(self):
        """Lädt die letzte Datei im Ordner"""
        if not self.folder_files:
            return
        self.current_file_index = len(self.folder_files) - 1
        self.load_fits_file(self.folder_files[self.current_file_index])
        self.update_navigation_buttons()
    
    def jump_to_file_dialog(self):
        """Dialog zum Springen zu einer bestimmten Datei-Nummer"""
        if not self.folder_files:
            QMessageBox.information(self, 'Kein Ordner', 'Kein Ordner geladen.')
            return
        
        num, ok = QInputDialog.getInt(
            self, 'Springe zu Datei',
            f'Datei-Nummer (1-{len(self.folder_files)}):',
            self.current_file_index + 1, 1, len(self.folder_files))
        
        if ok:
            self.current_file_index = num - 1
            self.load_fits_file(self.folder_files[self.current_file_index])
            self.update_navigation_buttons()
    
    def on_file_list_click(self, item):
        """Wird aufgerufen wenn im File Browser auf eine Datei geklickt wird"""
        filepath = item.data(Qt.UserRole)
        if filepath and filepath in self.folder_files:
            self.current_file_index = self.folder_files.index(filepath)
            self.load_fits_file(filepath)
            self.update_navigation_buttons()
    
    def filter_file_list(self):
        """Filtert die Dateiliste basierend auf Suchfeld"""
        self.update_file_list()
    
    def change_sort_mode(self, mode):
        """Ändert die Sortierungs-Methode"""
        self.sort_mode = mode
        self.update_file_list()
    
    def reload_folder(self):
        """Lädt den aktuellen Ordner neu"""
        if self.current_folder:
            self.load_folder(self.current_folder)
    
    def check_auto_load_folder(self, file_path):
        """Prüft ob automatisch der Ordner-Kontext geladen werden soll"""
        if self.current_folder:
            # Ordner bereits geladen
            return
        
        folder = os.path.dirname(file_path)
        fits_extensions = ('.fits', '.fit', '.fts', '.FITS', '.FIT', '.FTS')
        
        # Zähle FITS-Dateien im Ordner
        fits_count = 0
        for filename in os.listdir(folder):
            if filename.endswith(fits_extensions):
                fits_count += 1
                if fits_count > 1:  # Mindestens 2 Dateien
                    break
        
        if fits_count > 1:
            # Dialog anzeigen
            msg = QMessageBox()
            msg.setIcon(QMessageBox.Question)
            msg.setWindowTitle('🔍 Weitere FITS-Dateien gefunden')
            msg.setText(f'Im Ordner wurden {fits_count} FITS-Dateien gefunden.')
            msg.setInformativeText('Möchten Sie den Ordner-Kontext laden?\n\nDadurch wird Navigation zwischen den Dateien möglich (← → Tasten).')
            
            load_btn = msg.addButton('Ja, laden', QMessageBox.YesRole)
            msg.addButton('Nein, nur diese Datei', QMessageBox.NoRole)
            msg.setDefaultButton(load_btn)
            
            msg.exec_()
            
            if msg.clickedButton() == load_btn:
                self.load_folder(folder)
    
    def on_progress_bar_click(self, event):
        """Springt zu Position basierend auf Progress Bar Klick"""
        if not self.folder_files:
            return
        
        # Berechne Position basierend auf Klick
        width = self.progress_bar.width()
        click_x = event.pos().x()
        percentage = click_x / width
        
        new_index = int(percentage * len(self.folder_files))
        new_index = max(0, min(new_index, len(self.folder_files) - 1))
        
        self.current_file_index = new_index
        self.load_fits_file(self.folder_files[self.current_file_index])
        self.update_navigation_buttons()
    
    def keyPressEvent(self, event):
        """Erweiterte Tastatur-Navigation"""
        if event.key() == Qt.Key_Home:
            self.load_first_file()
        elif event.key() == Qt.Key_End:
            self.load_last_file()
        elif event.key() == Qt.Key_PageDown:
            # 10 Dateien vorwärts
            if self.folder_files:
                new_index = min(self.current_file_index + 10, len(self.folder_files) - 1)
                self.current_file_index = new_index
                self.load_fits_file(self.folder_files[self.current_file_index])
                self.update_navigation_buttons()
        elif event.key() == Qt.Key_PageUp:
            # 10 Dateien rückwärts
            if self.folder_files:
                new_index = max(self.current_file_index - 10, 0)
                self.current_file_index = new_index
                self.load_fits_file(self.folder_files[self.current_file_index])
                self.update_navigation_buttons()
        elif event.key() == Qt.Key_G and event.modifiers() == Qt.ControlModifier:
            self.jump_to_file_dialog()
        elif event.key() == Qt.Key_F and event.modifiers() == Qt.ControlModifier:
            if hasattr(self, 'search_field'):
                self.search_field.setFocus()
                self.search_field.selectAll()
        elif event.key() == Qt.Key_F5:
            self.reload_folder()
        else:
            super().keyPressEvent(event)
    
    def show_about(self):
        """Zeigt das Über-Dialog"""
        about_text = """
        <h2>FITS Viewer</h2>
        <p><b>Version 2.0.1 - Enhanced Navigation</b></p>
        <p>Ein professioneller Viewer für FITS-Dateien (Flexible Image Transport System)</p>
        
        <h3>Features:</h3>
        <ul>
        <li>📁 <b>File Browser Panel</b> mit Suche und Sortierung</li>
        <li>🔍 Intelligente Auto-Ordner-Erkennung</li>
        <li>⚡ Erweiterte Tastatur-Navigation (Home/End/PageUp/Down)</li>
        <li>📊 Progress Bar für Navigation</li>
        <li>🎨 17 Colormaps zur Auswahl</li>
        <li>🔧 5 Stretch-Algorithmen (Linear, Sqrt, Log, Power, Asinh)</li>
        <li>📈 Mehrere Interval-Optionen (ZScale, Percentile, etc.)</li>
        <li>📦 Multi-HDU Support</li>
        <li>🌍 WCS Koordinaten-Unterstützung</li>
        <li>📉 Statistiken und Histogramm</li>
        <li>🔎 Zoom und Pan</li>
        </ul>
        
        <p><b>Tastaturkürzel:</b> Drücken Sie F1 für eine vollständige Liste</p>
        
        <p>Basierend auf PyQt5, matplotlib, astropy und numpy</p>
        """
        QMessageBox.about(self, 'Über FITS Viewer', about_text)
    
    def show_shortcuts(self):
        """Zeigt Dialog mit Tastaturkürzeln"""
        shortcuts_text = """
        <h2>Tastaturkürzel - Version 2.0</h2>
        
        <h3>📁 Datei-Operationen:</h3>
        <table>
        <tr><td><b>Ctrl+O</b></td><td>Datei öffnen (mit Auto-Ordner-Erkennung)</td></tr>
        <tr><td><b>Ctrl+Shift+O</b></td><td>Ordner öffnen</td></tr>
        <tr><td><b>Ctrl+Q</b></td><td>Beenden</td></tr>
        <tr><td><b>F5</b></td><td>Ordner neu laden</td></tr>
        </table>
        
        <h3>⚡ Navigation (erweitert):</h3>
        <table>
        <tr><td><b>←</b> / <b>Left</b></td><td>Vorherige Datei</td></tr>
        <tr><td><b>→</b> / <b>Right</b></td><td>Nächste Datei</td></tr>
        <tr><td><b>Home</b></td><td>Erste Datei im Ordner</td></tr>
        <tr><td><b>End</b></td><td>Letzte Datei im Ordner</td></tr>
        <tr><td><b>Page Up</b></td><td>10 Dateien zurück</td></tr>
        <tr><td><b>Page Down</b></td><td>10 Dateien vorwärts</td></tr>
        <tr><td><b>Ctrl+G</b></td><td>Springe zu Datei-Nummer...</td></tr>
        <tr><td><b>Ctrl+F</b></td><td>Fokus auf Suchfeld</td></tr>
        </table>
        
        <h3>🔎 Ansicht:</h3>
        <table>
        <tr><td><b>Ctrl++</b></td><td>Vergrößern</td></tr>
        <tr><td><b>Ctrl+-</b></td><td>Verkleinern</td></tr>
        <tr><td><b>Ctrl+0</b></td><td>Ansicht zurücksetzen</td></tr>
        <tr><td><b>Mausrad</b></td><td>Zoom</td></tr>
        </table>
        
        <h3>❓ Hilfe:</h3>
        <table>
        <tr><td><b>F1</b></td><td>Diese Hilfe</td></tr>
        </table>
        
        <h3>🖱️ Maus-Aktionen:</h3>
        <ul>
        <li><b>Mausrad:</b> Zoom in/out</li>
        <li><b>Hover:</b> Zeigt Pixel-Koordinaten und Wert</li>
        <li><b>Linke Maustaste + Ziehen:</b> Bild verschieben (Pan)</li>
        <li><b>Klick auf Progress Bar:</b> Sprung zu Position</li>
        <li><b>Klick auf Datei (File Browser):</b> Datei laden</li>
        </ul>
        
        <h3>🎯 Tipps:</h3>
        <ul>
        <li>Suche im File Browser filtert in Echtzeit</li>
        <li>Sortierung per Radio-Buttons (Name/Datum/Größe)</li>
        <li>Progress Bar zeigt Position im Ordner</li>
        <li>Auto-Ordner-Erkennung lädt Kontext automatisch</li>
        </ul>
        """
        msg = QMessageBox(self)
        msg.setWindowTitle('Tastaturkürzel - FITS Viewer v2.0')
        msg.setTextFormat(Qt.RichText)
        msg.setText(shortcuts_text)
        msg.exec_()


def main():
    # Suppress Qt debug output
    os.environ['QT_LOGGING_RULES'] = '*.debug=false'
    
    parser = argparse.ArgumentParser(description='FITS File Viewer v2.0 - Enhanced Navigation')
    parser.add_argument('file', nargs='?', help='FITS file to open')
    args = parser.parse_args()
    
    app = QApplication(sys.argv)
    app.setApplicationName('FITS Viewer v2.0')
    
    viewer = FITSViewer()
    viewer.show()
    
    if args.file:
        def load_with_context():
            viewer.load_fits_file(args.file)
            viewer.check_auto_load_folder(args.file)
        QTimer.singleShot(100, load_with_context)
    
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()