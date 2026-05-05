from PySide6.QtWidgets import (
    QLabel,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

import core.utils as u


class ExportTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        self.btn_csv = QPushButton(f"{u.SAVE} Export channel statistics → CSV")
        self.btn_json = QPushButton(f"{u.SAVE} Export channel statistics → JSON")
        self.btn_png_wf = QPushButton(f"{u.SAVE} Save waterfall → PNG")
        self.btn_png_sp = QPushButton(f"{u.SAVE} Save spectrum → PNG")
        self.btn_png_lc = QPushButton(f"{u.SAVE} Save light curve → PNG")
        self.btn_png_vd = QPushButton(f"{u.SAVE} Save value distribution → PNG")
        self.btn_report = QPushButton(f"{u.SAVE} Export text report → TXT")
        self.log = QTextEdit()
        self.log.setReadOnly(True)
        layout.addWidget(QLabel("Choose what to export:"))
        layout.addWidget(self.btn_csv)
        layout.addWidget(self.btn_json)
        layout.addWidget(self.btn_png_wf)
        layout.addWidget(self.btn_png_sp)
        layout.addWidget(self.btn_png_lc)
        layout.addWidget(self.btn_png_vd)
        layout.addWidget(self.btn_report)
        layout.addStretch()
        layout.addWidget(QLabel("Export Log:"))
        layout.addWidget(self.log)
        self.setLayout(layout)

    def log_msg(self, msg):
        self.log.append(msg)
