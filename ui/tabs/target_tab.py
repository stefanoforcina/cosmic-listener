from PySide6.QtWidgets import (
    QLabel,
    QVBoxLayout,
    QWidget,
)

import core.utils as u
from ui.widgets.sky_viewer import SkyViewer


class TargetTab(QWidget):
    def __init__(self):
        super().__init__()
        self.label_title = QLabel(f"{u.TARGET} Target Coordinates")
        self.label_ra = QLabel("RA: -")
        self.label_dec = QLabel("Dec: -")
        self.label_status = QLabel(f"Status: {u.WARN} No target loaded")
        layout = QVBoxLayout()
        layout.addWidget(self.label_title)
        layout.addWidget(self.label_ra)
        layout.addWidget(self.label_dec)
        layout.addWidget(self.label_status)
        self.sky = SkyViewer()
        layout.addWidget(self.sky)
        layout.setStretch(4, 1)
        self.setLayout(layout)

    def update_target(self, ra, dec):
        ra_str = ra.to_string()
        dec_str = dec.to_string()
        ra_deg = float(ra.degree)
        dec_deg = float(dec.degree)
        self.label_ra.setText(f"RA: {ra_str}   |   {ra_deg:.6f}°")
        self.label_dec.setText(f"Dec: {dec_str}   |   {dec_deg:.6f}°")
        self.label_status.setText(f"Status: {u.OK} Valid target")
        if self.sky.page_ready:
            self.sky.view.page().runJavaScript(
                f"window.aladin && window.aladin.gotoRaDec({ra_deg}, {dec_deg});"
            )
