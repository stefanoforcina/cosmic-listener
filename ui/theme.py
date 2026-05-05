from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPalette


def set_dark_theme(palette):
    p = palette
    p.setColor(QPalette.ColorRole.Window, QColor(53, 53, 53))
    p.setColor(QPalette.ColorRole.WindowText, Qt.GlobalColor.white)
    p.setColor(QPalette.ColorRole.Base, QColor(35, 35, 35))
    p.setColor(QPalette.ColorRole.Text, Qt.GlobalColor.white)
    p.setColor(QPalette.ColorRole.Button, QColor(53, 53, 53))
    p.setColor(QPalette.ColorRole.ButtonText, Qt.GlobalColor.white)
    p.setColor(QPalette.ColorRole.Highlight, QColor(42, 130, 218))
    p.setColor(QPalette.ColorRole.HighlightedText, QColor(35, 35, 35))


def set_light_theme(palette):
    palette.setColor(QPalette.ColorRole.Window, QColor(245, 246, 247))
    palette.setColor(QPalette.ColorRole.WindowText, QColor(40, 40, 40))
    palette.setColor(QPalette.ColorRole.Base, QColor(255, 255, 255))
    palette.setColor(QPalette.ColorRole.AlternateBase, QColor(240, 240, 240))
    palette.setColor(QPalette.ColorRole.Text, QColor(40, 40, 40))
    palette.setColor(QPalette.ColorRole.Button, QColor(235, 235, 235))
    palette.setColor(QPalette.ColorRole.ButtonText, QColor(40, 40, 40))
    palette.setColor(QPalette.ColorRole.Highlight, QColor(70, 140, 220))
    palette.setColor(QPalette.ColorRole.HighlightedText, QColor(255, 255, 255))
    palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(255, 255, 220))
    palette.setColor(QPalette.ColorRole.ToolTipText, QColor(40, 40, 40))
