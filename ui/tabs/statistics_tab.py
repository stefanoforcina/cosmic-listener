import numpy as np
from PySide6.QtWidgets import (
    QLabel,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)
from scipy.stats import kurtosis, skew


class StatisticsTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()

        self.text = QTextEdit()
        self.text.setReadOnly(True)
        self.text.setFontFamily("Courier New")

        layout.addWidget(QLabel("Dataset statistics:"))
        layout.addWidget(self.text)
        self.setLayout(layout)

    def populate(self, data: np.ndarray, freqs: np.ndarray = None):
        lines = []

        lines.append("=== GLOBAL STATISTICS ===")
        lines.append(f"  Shape:               {data.shape}")
        lines.append(f"  Min:                 {np.min(data):.4f}")
        lines.append(f"  Max:                 {np.max(data):.4f}")
        lines.append(f"  Mean:                {np.mean(data):.4f}")
        lines.append(f"  Std deviation:       {np.std(data):.4f}")
        lines.append(f"  Median:              {np.median(data):.4f}")
        lines.append(f"  Kurtosis:            {kurtosis(data.flatten()):.4f}")
        lines.append(f"  Skewness:            {skew(data.flatten()):.4f}")

        lines.append("")
        lines.append("=== STATISTICS BY CHANNEL (first 100) ===")
        lines.append(
            f"  {'Channel':>8}  {'Freq (MHz)':>12}  {'Mean':>10}  {'Std':>10}  {'Max':>10}"
        )
        lines.append("  " + "-" * 60)

        n_channels = min(100, data.shape[-1])
        for i in range(n_channels):
            col = data[:, i] if data.ndim > 1 else data[i : i + 1]
            freq_str = (
                f"{freqs[i]:.4f}" if freqs is not None and i < len(freqs) else "N/A"
            )
            lines.append(
                f"  {i:>8}  {freq_str:>12}  {np.mean(col):>10.4f}  "
                f"{np.std(col):>10.4f}  {np.max(col):>10.4f}"
            )

        self.text.setPlainText("\n".join(lines))
