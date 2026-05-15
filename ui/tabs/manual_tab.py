from PySide6.QtWidgets import (
    QComboBox,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

import core.utils as u
from core.analyzer import analyze


class ManualAnalysisTab(QWidget):
    def __init__(self, app, parent=None):
        super().__init__(parent)
        self.app = app

        main_layout = QVBoxLayout()
        group = QGroupBox("Select .fil file to analyze")
        group_layout = QVBoxLayout()

        top_bar = QHBoxLayout()

        # Widget
        self.btn_select = QPushButton(f"{u.FILE} Select folder")
        self.combo_files = QComboBox()
        self.btn_analyze = QPushButton(f"{u.RUN} Analyze")
        # Links
        self.btn_select.clicked.connect(self.app.select_folder)
        self.btn_analyze.clicked.connect(lambda: analyze(self.app))
        # Top bar
        top_bar.addWidget(self.btn_select)
        top_bar.addWidget(self.combo_files, stretch=1)
        top_bar.addWidget(self.btn_analyze)
        group_layout.addLayout(top_bar)
        # Info
        self.label_file = QLabel("File: -")
        self.label_size = QLabel("Dimension: -")
        self.label_duration = QLabel("Duration: -")
        self.label_freq = QLabel("Frequency: -")
        group_layout.addWidget(self.label_file)
        group_layout.addWidget(self.label_size)
        group_layout.addWidget(self.label_duration)
        group_layout.addWidget(self.label_freq)
        # Table

        group_layout.addWidget(QLabel(".fil file header Metadata:"))
        group.setLayout(group_layout)
        main_layout.addWidget(group)

        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels(["Field", "Value"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        main_layout.addWidget(self.table)

        self.setLayout(main_layout)

    def populate(
        self, header: dict, file_path="", size_str="", durata_str="", freqs=None
    ):
        self.label_file.setText(f"File: {file_path}")
        self.label_size.setText(f"File size: {size_str}")
        self.label_duration.setText(f"Duration: {durata_str}")
        if freqs is not None:
            self.label_freq.setText(f"Frequency: {freqs[0]:.2f} → {freqs[-1]:.2f} MHz")
        else:
            self.label_freq.setText("Frequency: -")
        self.table.setRowCount(0)
        for key, value in header.items():
            row = self.table.rowCount()
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(str(key)))
            self.table.setItem(row, 1, QTableWidgetItem(str(value)))
