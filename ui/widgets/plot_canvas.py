from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class PlotCanvas(FigureCanvas):
    def __init__(self, parent=None, figsize=(8, 4)):
        fig = Figure(figsize=figsize, tight_layout=True)
        super().__init__(fig)
        self.setParent(parent)
        self.figure = fig

    def clear(self):
        self.figure.clear()

    def get_ax(self):
        self.clear()
        return self.figure.add_subplot(111)
