from PySide6.QtWidgets import (
    QGroupBox,
    QLabel,
    QVBoxLayout,
    QWidget,
)

import core.utils as u
from ui.widgets.sky_viewer import SkyViewer


class TargetTab(QWidget):
    def __init__(self):
        super().__init__()

        self.label_ra = QLabel("RA: -")
        self.label_dec = QLabel("Dec: -")
        self.label_status = QLabel(f"Status: {u.WARN} No target loaded")

        main_layout = QVBoxLayout()

        group = QGroupBox("Target Coordinates")
        group_layout = QVBoxLayout()

        group_layout.addWidget(self.label_ra)
        group_layout.addWidget(self.label_dec)
        group_layout.addWidget(self.label_status)

        group.setLayout(group_layout)
        main_layout.addWidget(group)

        self.sky = SkyViewer()
        main_layout.addWidget(self.sky)
        main_layout.setStretch(4, 1)
        self.setLayout(main_layout)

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
