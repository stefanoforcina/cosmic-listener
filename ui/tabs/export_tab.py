from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSizePolicy,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

import core.utils as u


class ExportTab(QWidget):
    def __init__(self):
        super().__init__()

        main_layout = QVBoxLayout()
        group = QGroupBox("Data and image export")
        group_layout = QVBoxLayout()
        group_layout.setContentsMargins(8, 8, 8, 8)
        group_layout.setSpacing(6)

        top_row = QHBoxLayout()
        top_row.setContentsMargins(0, 0, 0, 0)
        top_row.setSpacing(24)
        top_row.setAlignment(Qt.AlignmentFlag.AlignTop)

        # Left column
        col_data = QVBoxLayout()
        col_data.setContentsMargins(0, 0, 0, 0)
        col_data.setSpacing(4)
        col_data.addWidget(QLabel("Export data"))
        self.btn_csv = QPushButton(f"{u.SAVE} Export channel statistics → CSV")
        self.btn_json = QPushButton(f"{u.SAVE} Export channel statistics → JSON")
        self.btn_sqlite = QPushButton(f"{u.SAVE} Export channel statistics → SQLite")
        self.btn_report = QPushButton(f"{u.SAVE} Export text report → TXT")

        for btn in [
            self.btn_csv,
            self.btn_json,
            self.btn_sqlite,
            self.btn_report,
        ]:
            btn.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
            col_data.addWidget(btn, alignment=Qt.AlignmentFlag.AlignLeft)

        # Right column
        col_images = QVBoxLayout()
        col_images.setContentsMargins(0, 0, 0, 0)
        col_images.setSpacing(4)
        col_images.addWidget(QLabel("Save images"))
        self.btn_png_wf = QPushButton(f"{u.SAVE} Save waterfall → PNG")
        self.btn_png_sp = QPushButton(f"{u.SAVE} Save spectrum → PNG")
        self.btn_png_lc = QPushButton(f"{u.SAVE} Save light curve → PNG")
        self.btn_png_vd = QPushButton(f"{u.SAVE} Save value distribution → PNG")

        for btn in [
            self.btn_png_wf,
            self.btn_png_sp,
            self.btn_png_lc,
            self.btn_png_vd,
        ]:
            btn.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
            col_images.addWidget(btn, alignment=Qt.AlignmentFlag.AlignLeft)

        # Wrappers
        left_widget = QWidget()
        left_widget.setContentsMargins(0, 0, 0, 0)
        left_widget.setLayout(col_data)
        right_widget = QWidget()
        right_widget.setContentsMargins(0, 0, 0, 0)
        right_widget.setLayout(col_images)

        # Top row
        top_row.addWidget(left_widget, alignment=Qt.AlignmentFlag.AlignTop)
        top_row.addWidget(right_widget, alignment=Qt.AlignmentFlag.AlignTop)
        top_row.addStretch()

        # Group
        group_layout.addLayout(top_row)
        group.setLayout(group_layout)

        # Main layout
        main_layout.addWidget(group)
        main_layout.addSpacing(6)
        main_layout.addWidget(QLabel("Export Log"))
        self.log = QTextEdit()
        self.log.setReadOnly(True)
        main_layout.addWidget(self.log)
        self.setLayout(main_layout)

    def log_msg(self, msg):
        self.log.append(msg)
