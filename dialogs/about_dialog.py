from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QDialog, QLabel, QPushButton, QVBoxLayout


class AboutDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("About Cosmic Listener")
        self.setFixedSize(420, 320)
        layout = QVBoxLayout()

        # Logo
        logo = QLabel()
        pixmap = QPixmap("images/logo.png")
        logo.setPixmap(
            pixmap.scaled(
                120,
                120,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
        )
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Title
        title = QLabel("Cosmic Listener")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            font-size: 22px;
            font-weight: bold;
        """)

        # Description
        text = QLabel(
            "Cosmic Listener is a free and open-source software project\n"
            "created for radio signal analysis and exploration.\n\n"
            "Developed by Stefano Forcina with passion for astronomy,\n"
            "technology, and scientific discovery.\n\n"
            "This software is distributed freely and can be\n"
            "used, modified, and shared by anyone.\n\n"
            "Version 1.0.0"
        )
        text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        text.setWordWrap(True)

        # Close button
        btn_close = QPushButton("Close")
        btn_close.clicked.connect(self.close)

        layout.addStretch()
        layout.addWidget(logo)
        layout.addWidget(title)
        layout.addSpacing(10)
        layout.addWidget(text)
        layout.addStretch()
        layout.addWidget(btn_close)

        self.setLayout(layout)
