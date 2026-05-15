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
        group = QGroupBox("Data and Image Export")
        group_layout = QVBoxLayout()
        top_row = QHBoxLayout()

        # Left column
        col_data = QVBoxLayout()
        col_data.addWidget(QLabel("Export data"))
        self.btn_csv = QPushButton(f"{u.SAVE} Export channel statistics → CSV")
        self.btn_json = QPushButton(f"{u.SAVE} Export channel statistics → JSON")
        self.btn_report = QPushButton(f"{u.SAVE} Export text report → TXT")
        for btn in [
            self.btn_csv,
            self.btn_json,
            self.btn_report,
        ]:
            btn.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
            col_data.addWidget(btn, alignment=Qt.AlignmentFlag.AlignLeft)

        # Right column
        col_images = QVBoxLayout()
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
        wrapper_left = QWidget()
        wrapper_left.setLayout(col_data)
        wrapper_right = QWidget()
        wrapper_right.setLayout(col_images)
        top_row.addWidget(wrapper_left, alignment=Qt.AlignmentFlag.AlignTop)
        top_row.addSpacing(24)
        top_row.addWidget(wrapper_right, alignment=Qt.AlignmentFlag.AlignTop)
        top_row.addStretch()

        # Main layout
        group_layout.addLayout(top_row)
        group.setLayout(group_layout)
        main_layout.addWidget(group)

        main_layout.addSpacing(8)
        main_layout.addWidget(QLabel("Export Log"))
        self.log = QTextEdit()
        self.log.setReadOnly(True)
        main_layout.addWidget(self.log)
        self.setLayout(main_layout)

    def log_msg(self, msg):
        self.log.append(msg)
