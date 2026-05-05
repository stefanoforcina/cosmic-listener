import os
import sys

os.environ["QT_API"] = "pyside6"

from PySide6.QtWidgets import (
    QApplication,
)

from ui.app import App

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = App()
    window.show()
    sys.exit(app.exec())
