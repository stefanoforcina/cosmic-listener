import os

from PySide6.QtCore import QUrl
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import (
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)


class SkyViewer(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        self.view = QWebEngineView()
        self.view.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding
        )
        layout.addWidget(self.view)
        self.page_ready = False
        self.view.loadFinished.connect(self.on_loaded)
        self.load_aladin()

    def load_aladin(self):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(os.path.dirname(base_dir))
        file_path = os.path.join(project_root, "data", "aladin.html")
        if not os.path.exists(file_path):
            print("Aladin file not found:", file_path)
            return
        with open(file_path, "r", encoding="utf-8") as f:
            html = f.read()
        self.view.setHtml(html, QUrl("https://aladin.cds.unistra.fr/"))

    def on_loaded(self):
        self.page_ready = True
