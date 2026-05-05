from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QLabel,
    QVBoxLayout,
    QWidget,
)

from ui.widgets.plot_canvas import PlotCanvas


class TabViewer(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        self.label = QLabel("Click on a waterfall plot to display it here")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.label)
        self.canvas = PlotCanvas(figsize=(10, 6))
        layout.addWidget(self.canvas, stretch=1)
        layout.addStretch()
        self.setLayout(layout)

    def show_waterfall(self, data, vmin, vmax):
        ax = self.canvas.get_ax()
        ax.clear()
        im = ax.imshow(
            data,
            aspect="auto",
            cmap="viridis",
            origin="upper",
            vmin=vmin,
            vmax=vmax,
        )
        # Colorbar
        cbar = self.canvas.figure.colorbar(
            im,
            ax=ax,
            orientation="vertical",
            # pad=0.05,
            fraction=0.02,
            aspect=40,
        )
        cbar.set_label("Power [dB]")
        ax.set_title("Waterfall")
        ax.set_xlabel("Frequency [MHz]")
        ax.set_ylabel("Time [s]")
        self.label.hide()
        self.canvas.draw()
