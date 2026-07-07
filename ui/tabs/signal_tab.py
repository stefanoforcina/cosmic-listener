import core.utils as u
import numpy as np
from core.analyzer import rileva
from matplotlib.lines import Line2D
from PySide6.QtWidgets import (
    QDoubleSpinBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSizePolicy,
    QSpinBox,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)
from ui.widgets.plot_canvas import PlotCanvas


class SignalDetectionTab(QWidget):
    def __init__(self):
        super().__init__()

        main_layout = QVBoxLayout()
        group = QGroupBox("Detection parameters")
        group_layout = QVBoxLayout()

        # SNR
        row_snr = QHBoxLayout()
        self.spin_soglia = QDoubleSpinBox()
        self.spin_soglia.setRange(1.0, 20.0)
        self.spin_soglia.setValue(3.0)
        self.spin_soglia.setSuffix("  σ (sigma)")
        self.spin_soglia.setFixedWidth(200)
        row_snr.addWidget(QLabel("SNR threshold"))
        row_snr.addWidget(self.spin_soglia)
        row_snr.addStretch()

        # Channels
        row_canali = QHBoxLayout()
        self.spin_min_canali = QSpinBox()
        self.spin_min_canali.setRange(1, 100)
        self.spin_min_canali.setValue(1)
        self.spin_min_canali.setFixedWidth(200)
        row_canali.addWidget(QLabel("Min consecutive channels"))
        row_canali.addWidget(self.spin_min_canali)
        row_canali.addStretch()

        # Button
        btn_row = QHBoxLayout()
        btn_row.setContentsMargins(0, 8, 0, 0)
        self.btn_rileva = QPushButton(f"{u.SEARCH} Detect signals")
        self.btn_rileva.setSizePolicy(
            QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed
        )
        btn_row.addWidget(self.btn_rileva)
        btn_row.addStretch()

        # Add rows
        group_layout.addLayout(row_snr)
        group_layout.addLayout(row_canali)
        group_layout.addLayout(btn_row)
        group.setLayout(group_layout)

        # Results
        self.result_text = QTextEdit()
        self.result_text.setReadOnly(True)
        self.result_text.setFontFamily("Courier New")
        self.canvas_picchi = PlotCanvas(figsize=(8, 3))
        main_layout.addWidget(group)
        main_layout.addWidget(QLabel("Detected signals:"))
        main_layout.addWidget(self.result_text)
        main_layout.addWidget(self.canvas_picchi)
        self.setLayout(main_layout)
        self._data = None
        self._freqs = None
        self.btn_rileva.clicked.connect(self.on_rileva)

    def set_data(self, data: np.ndarray, freqs: np.ndarray = None):
        self._data = data
        self._freqs = freqs

    def on_rileva(self):
        if self._data is None:
            self.result_text.setPlainText("No file loaded.")
            return
        data = self._data
        soglia = self.spin_soglia.value()
        min_canali = self.spin_min_canali.value()
        freqs = self._freqs
        step = max(1, data.shape[1] // u.MAX_SIGNAL_CHANNELS)
        if step > 1:
            data = data[:, ::step]
            if freqs is not None:
                freqs = freqs[::step]
        testo, gruppi, best_group, soglia_val = rileva(data, soglia, min_canali, freqs)
        self.result_text.setPlainText(testo)
        self.plot_peaks(data, freqs, gruppi, best_group, soglia_val)

    def plot_peaks(self, data, freqs, gruppi, best_group, soglia):
        ax = self.canvas_picchi.get_ax()
        ax.clear()
        spectrum = np.mean(data, axis=0)
        x = np.array(freqs) if freqs is not None else np.arange(len(spectrum))

        # spectrum
        ax.plot(x, spectrum, linewidth=1, color="cyan")
        # threshold
        ax.axhline(
            soglia,
            color="limegreen",
            linestyle="--",
            linewidth=1,
        )

        # highlight signals
        other_labeled = False

        for g in gruppi:
            if len(g) == 0:
                continue
            xg = x[g]
            if best_group is not None and g == best_group:
                ax.axvspan(
                    xg[0],
                    xg[-1],
                    alpha=0.4,
                    color="red",
                    label="Best signal",
                )
            else:
                if not other_labeled:
                    ax.axvspan(
                        xg[0],
                        xg[-1],
                        alpha=0.3,
                        color="mediumpurple",
                        label="Other signals",
                    )
                    other_labeled = True
                else:
                    ax.axvspan(
                        xg[0],
                        xg[-1],
                        alpha=0.3,
                        color="mediumpurple",
                    )

        # legend
        legend_elements = [
            Line2D([0], [0], color="cyan", lw=2, label="Spectrum"),
            Line2D(
                [0],
                [0],
                color="limegreen",
                lw=2,
                linestyle="--",
                label="Threshold",
            ),
            Line2D([0], [0], color="red", lw=2, label="Best signal"),
            Line2D([0], [0], color="mediumpurple", lw=2, label="Other signals"),
        ]
        ax.legend(handles=legend_elements)

        # labels
        ax.set_xlabel("Frequency [MHz]" if self._freqs is not None else "Channel")
        ax.set_ylabel("Power")
        ax.set_title("Signal Detection")
        ax.grid(True, alpha=0.3)
        self.canvas_picchi.draw()
