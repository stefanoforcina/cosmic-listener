import core.utils as u
import numpy as np
from core.utils import compute_snr_scores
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

    def populate(
        self, data: np.ndarray, freqs: np.ndarray = None, best_snr: float = None
    ):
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
        if best_snr is not None:
            lines.append(f"  Best SNR:            {best_snr:.4f}")

        lines.append("")
        lines.append("=== STATISTICS BY CHANNEL (first 100) ===")
        lines.append(
            f"  {'Channel':>8}  {'Freq (MHz)':>12}  {'Mean':>14}  "
            f"{'Std':>14}  {'Max':>14}  {'SNR':>10}"
        )
        lines.append("  " + "-" * 82)

        snr_scores = u.compute_snr_scores(data)
        sorted_idx = np.argsort(snr_scores)[::-1]
        n_channels = min(100, len(sorted_idx))

        for idx in sorted_idx[:n_channels]:
            col = data[:, idx] if data.ndim > 1 else data[idx : idx + 1]
            freq_str = (
                f"{freqs[idx]:.4f}" if freqs is not None and idx < len(freqs) else "N/A"
            )

            lines.append(
                f"  {idx:>8}  {freq_str:>12}  "
                f"{np.mean(col):>14.4f}  "
                f"{np.std(col):>14.4f}  "
                f"{np.max(col):>14.4f}  "
                f"{snr_scores[idx]:>10.4f}"
            )

        self.text.setPlainText("\n".join(lines))
