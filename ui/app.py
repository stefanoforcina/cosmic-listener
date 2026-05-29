import os

os.environ["QT_API"] = "pyside6"

from PySide6.QtCore import QSettings
from PySide6.QtGui import QAction, QActionGroup, QIcon, QPalette
from PySide6.QtWidgets import (
    QApplication,
    QFileDialog,
    QLabel,
    QMainWindow,
    QTabWidget,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

import core.utils as u
from core.downloader import start_download
from core.exporter import (
    export_csv,
    export_json,
    export_png_light_curve,
    export_png_spectrum,
    export_png_value_dis,
    export_png_waterfall,
    export_report,
    export_sqlite,
)
from core.file_manager import get_fil_files
from ui.dialogs.about_dialog import AboutDialog
from ui.dialogs.guide_dialog import GuideDialog
from ui.tabs.automatic_tab import AutomaticAnalysisTab
from ui.tabs.export_tab import ExportTab
from ui.tabs.manual_tab import ManualAnalysisTab
from ui.tabs.plots_tab import PlotsTab
from ui.tabs.results_tab import ResultsTab
from ui.tabs.signal_tab import SignalDetectionTab
from ui.tabs.statistics_tab import StatisticsTab
from ui.tabs.target_tab import TargetTab
from ui.tabs.viewer_tab import TabViewer
from ui.theme import set_dark_theme as dark_theme
from ui.theme import set_light_theme as light_theme


class App(QMainWindow):
    def __init__(self):
        super().__init__()
        self.set_dark_theme()
        self.setWindowTitle("Cosmic Listener v1.0.0")
        self.setWindowIcon(QIcon("images/favicon.ico"))
        self.resize(1200, 800)
        self._wf = None
        self._data = None
        self._freqs = None
        main_layout = QVBoxLayout()

        # Menu bar
        menu_bar = self.menuBar()
        self.file_menu = menu_bar.addMenu("File")
        self.exit_action = QAction(f"{u.QUIT} Quit", self)
        self.exit_action.triggered.connect(self.close)
        self.file_menu.addAction(self.exit_action)
        self.aspetto_menu = menu_bar.addMenu("Appearance")
        self.azione_scuro = QAction("🌙 Dark", self)
        self.azione_chiaro = QAction("☀️ Light", self)
        self.azione_scuro.setCheckable(True)
        self.azione_chiaro.setCheckable(True)
        self.gruppo_tema = QActionGroup(self)
        self.gruppo_tema.setExclusive(True)
        self.gruppo_tema.addAction(self.azione_scuro)
        self.gruppo_tema.addAction(self.azione_chiaro)
        self.azione_scuro.triggered.connect(self.set_dark_theme)
        self.azione_chiaro.triggered.connect(self.set_light_theme)
        self.aspetto_menu.addAction(self.azione_scuro)
        self.aspetto_menu.addAction(self.azione_chiaro)
        self.azione_scuro.setChecked(True)
        self.set_dark_theme()
        settings = QSettings("SETI", "App")
        tema = settings.value("tema", "dark")
        if tema == "dark":
            self.azione_scuro.setChecked(True)
            self.set_dark_theme()
        else:
            self.azione_chiaro.setChecked(True)
            self.set_light_theme()
        self.aiuto_menu = menu_bar.addMenu("Help")
        azione_guida = QAction(f"{u.GUIDE} User guide", self)
        azione_informazioni = QAction(f"{u.INFO} About", self)
        self.aiuto_menu.addAction(azione_guida)
        self.aiuto_menu.addAction(azione_informazioni)
        azione_informazioni.triggered.connect(self.show_about)
        azione_guida.triggered.connect(self.open_guide)

        # Tab widget
        self.tabs = QTabWidget()
        self.tab_manual = ManualAnalysisTab(self)
        self.tab_auto = AutomaticAnalysisTab(self.on_start_download, self.log)
        self.tab_stats = StatisticsTab()
        self.tab_signal = SignalDetectionTab()
        self.tab_viewer = TabViewer()
        self.tab_target = TargetTab()
        self.tab_plots = PlotsTab(self.tab_viewer, self.tabs)
        self.tab_results = ResultsTab()
        self.tab_export = ExportTab()
        self.tabs.addTab(self.tab_manual, f"{u.FILE} Manual")
        self.tabs.addTab(self.tab_auto, f"{u.AUTO} Automatic")
        self.tabs.addTab(self.tab_stats, f"{u.STATS} Statistics")
        self.tabs.addTab(self.tab_plots, f"{u.PLOT} Plots")
        self.tabs.addTab(self.tab_signal, f"{u.SIGNAL} Signals")
        self.tabs.addTab(self.tab_results, f"{u.RESULT} Results")
        self.tabs.addTab(self.tab_viewer, f"{u.SEARCH} Viewer")
        self.tabs.addTab(self.tab_target, f"{u.TARGET} Target")
        self.tabs.addTab(self.tab_export, f"{u.SAVE} Export")

        # Global log
        self.log_area = QTextEdit()
        self.log_area.setReadOnly(True)
        self.log_area.setMaximumHeight(120)
        main_layout.addWidget(self.tabs)
        main_layout.addWidget(QLabel("Log:"))
        main_layout.addWidget(self.log_area)
        central = QWidget()
        central.setLayout(main_layout)
        self.setCentralWidget(central)

        # Connect export buttons
        self.tab_export.btn_csv.clicked.connect(lambda: export_csv(self))
        self.tab_export.btn_png_wf.clicked.connect(lambda: export_png_waterfall(self))
        self.tab_export.btn_png_sp.clicked.connect(lambda: export_png_spectrum(self))
        self.tab_export.btn_png_lc.clicked.connect(lambda: export_png_light_curve(self))
        self.tab_export.btn_png_vd.clicked.connect(lambda: export_png_value_dis(self))
        self.tab_export.btn_report.clicked.connect(lambda: export_report(self))
        self.tab_export.btn_json.clicked.connect(lambda: export_json(self))
        self.tab_export.btn_sqlite.clicked.connect(lambda: export_sqlite(self))

    def select_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Select folder")
        if not folder:
            return
        self.tab_manual.combo_files.clear()
        files = get_fil_files(folder)
        if not files:
            self.log(f"{u.WARN} No .fil file found")
            return
        self.tab_manual.combo_files.blockSignals(True)
        self.tab_manual.combo_files.clear()
        for file in files:
            full_path = os.path.join(folder, file)
            size = os.path.getsize(full_path)
            size_str = u.format_size(size)
            label = f"{file} ({size_str})"
            self.tab_manual.combo_files.addItem(label, full_path)
        self.tab_manual.combo_files.blockSignals(False)
        self.tab_manual.combo_files.setCurrentIndex(0)
        self.log(f"{u.FILE} Found {len(files)} file .fil")

    def log(self, msg):
        self.log_area.append(msg)

    def on_start_download(self):
        start_download(self)

    def set_dark_theme(self):
        app = QApplication.instance()
        app.setStyle("Fusion")
        palette = QPalette()
        dark_theme(palette)
        app.setPalette(palette)

    def set_light_theme(self):
        app = QApplication.instance()
        app.setStyle("Fusion")
        palette = QPalette()
        light_theme(palette)
        app.setPalette(palette)

    def show_about(self):
        dialog = AboutDialog(self)
        dialog.exec()

    def open_guide(self):
        dialog = GuideDialog(self)
        dialog.exec()
