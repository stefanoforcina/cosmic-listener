import json

import numpy as np
from PySide6.QtWidgets import QFileDialog

import core.utils as u


def export_csv(self):
    if self._data is None:
        self.tab_export.log_msg(f"{u.WARN} No data loaded")
        return
    path, _ = QFileDialog.getSaveFileName(
        self, "Save CSV", "statistics.csv", "CSV (*.csv)"
    )
    if not path:
        return
    import csv

    spectrum = np.mean(self._data, axis=0)
    std_per_channel = np.std(self._data, axis=0)
    max_per_channel = np.max(self._data, axis=0)
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["channel", "frequency_mhz", "mean", "std", "max"])
        for i in range(len(spectrum)):
            freq = (
                self._freqs[i]
                if self._freqs is not None and i < len(self._freqs)
                else ""
            )
            writer.writerow(
                [
                    i,
                    freq,
                    f"{spectrum[i]:.6f}",
                    f"{std_per_channel[i]:.6f}",
                    f"{max_per_channel[i]:.6f}",
                ]
            )

    self.tab_export.log_msg(f"{u.OK} CSV saved: {path}")


def export_png_waterfall(self):
    if self._data is None:
        self.tab_export.log_msg(f"{u.WARN} No data loaded")
        return
    path, _ = QFileDialog.getSaveFileName(
        self, "Save PNG", "waterfall.png", "PNG (*.png)"
    )
    if path:
        self.tab_plots.canvas_waterfall.figure.savefig(
            path, dpi=300, bbox_inches="tight"
        )
        self.tab_export.log_msg(f"{u.OK} Waterfall saved: {path}")


def export_png_spectrum(self):
    if self._data is None:
        self.tab_export.log_msg(f"{u.WARN} No data loaded")
        return
    path, _ = QFileDialog.getSaveFileName(
        self, "Save PNG", "spectrum.png", "PNG (*.png)"
    )
    if path:
        self.tab_plots.canvas_spectrum.figure.savefig(
            path, dpi=300, bbox_inches="tight"
        )
        self.tab_export.log_msg(f"{u.OK} Spectrum saved: {path}")


def export_png_light_curve(self):
    if self._data is None:
        self.tab_export.log_msg(f"{u.WARN} No data loaded")
        return
    path, _ = QFileDialog.getSaveFileName(
        self, "Save PNG", "light_curve.png", "PNG (*.png)"
    )
    if path:
        self.tab_plots.canvas_light_curve.figure.savefig(
            path, dpi=300, bbox_inches="tight"
        )
        self.tab_export.log_msg(f"{u.OK} Light curve saved: {path}")


def export_png_value_dis(self):
    if self._data is None:
        self.tab_export.log_msg(f"{u.WARN} No data loaded")
        return
    path, _ = QFileDialog.getSaveFileName(
        self, "Save PNG", "value_distribution.png", "PNG (*.png)"
    )
    if path:
        self.tab_plots.canvas_hist.figure.savefig(path, dpi=300, bbox_inches="tight")
        self.tab_export.log_msg(f"{u.OK} Value distribution saved: {path}")


def export_report(self):
    if self._wf is None:
        self.tab_export.log_msg(f"{u.WARN} No data loaded")
        return
    path, _ = QFileDialog.getSaveFileName(
        self, "Save TXT", "report.txt", "Text (*.txt)"
    )
    if not path:
        return
    lines = []
    lines.append("=== .FIL FILE ANALYSIS REPORT ===\n")
    lines.append("--- HEADER ---")
    for k, v in self._wf.header.items():
        lines.append(f"  {k}: {v}")
    lines.append("\n--- STATISTICS ---")
    lines.append(self.tab_stats.text.toPlainText())
    lines.append("\n--- DETECTED SIGNALS ---")
    lines.append(self.tab_signal.result_text.toPlainText())
    with open(path, "w") as f:
        f.write("\n".join(lines))
    self.tab_export.log_msg(f"{u.OK} Report saved: {path}")


def export_json(self):
    if self._data is None:
        self.tab_export.log_msg(f"{u.WARN} No data loaded")
        return
    path, _ = QFileDialog.getSaveFileName(
        self, "Save JSON", "statistics.json", "JSON (*.json)"
    )
    if not path:
        return
    spectrum = np.mean(self._data, axis=0)
    std_per_channel = np.std(self._data, axis=0)
    max_per_channel = np.max(self._data, axis=0)
    data = []
    for i in range(len(spectrum)):
        freq = (
            self._freqs[i] if self._freqs is not None and i < len(self._freqs) else None
        )
        data.append(
            {
                "channel": i,
                "frequency_mhz": freq,
                "mean": float(spectrum[i]),
                "std": float(std_per_channel[i]),
                "max": float(max_per_channel[i]),
            }
        )
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    self.tab_export.log_msg(f"{u.OK} JSON saved: {path}")
