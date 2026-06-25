import json
import os
import sqlite3

import core.utils as u
import numpy as np
from core.utils import compute_best_snr, compute_snr_scores
from PySide6.QtWidgets import QFileDialog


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
    snr_scores = u.compute_snr_scores(self._data)
    best_snr = u.compute_best_snr(self._data)

    channels = []
    header = self._wf.header if self._wf else {}
    header_clean = {}
    for k, v in header.items():
        try:
            header_clean[k] = str(v)
        except Exception:
            header_clean[k] = "unserializable"
    for i in range(len(spectrum)):
        freq = (
            float(self._freqs[i])
            if self._freqs is not None and i < len(self._freqs)
            else None
        )
        score = float(snr_scores[i])
        channels.append(
            {
                "channel": i,
                "frequency_mhz": freq,
                "mean": float(spectrum[i]),
                "std": float(std_per_channel[i]),
                "max": float(max_per_channel[i]),
                "snr_score": score,
                "candidate": score > 5,
            }
        )
    foff = header.get("foff")
    tsamp = header.get("tsamp")
    export_data = {
        "format_version": "1.0",
        "metadata": {
            "source_file": str(getattr(self._wf, "filename", "unknown")),
            "header": header_clean,
            "n_channels": int(self._data.shape[1]),
            "n_integrations": int(self._data.shape[0]),
            "dtype": str(self._data.dtype),
            "shape": list(self._data.shape),
            "frequency": {
                "start_mhz": (
                    float(self._freqs[0]) if self._freqs is not None else None
                ),
                "end_mhz": (
                    float(self._freqs[-1]) if self._freqs is not None else None
                ),
                "channel_offset_mhz": (float(foff) if foff is not None else None),
            },
            "observation": {
                "sampling_time_sec": (float(tsamp) if tsamp is not None else None),
                "source_name": str(header.get("source_name", "unknown")),
            },
        },
        "statistics": {
            "global": {
                "min": float(np.min(self._data)),
                "max": float(np.max(self._data)),
                "mean": float(np.mean(self._data)),
                "std": float(np.std(self._data)),
                "median": float(np.median(self._data)),
            }
        },
        "signals": {
            "best_snr": best_snr,
            "candidate_count": int(np.sum(snr_scores > 5)),
        },
        "channels": channels,
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(export_data, f, indent=4)
    self.tab_export.log_msg(f"{u.OK} JSON saved: {path}")


def create_sqlite_tables(cur):
    cur.execute("""
    CREATE TABLE IF NOT EXISTS observations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        format_version TEXT,
        source_file TEXT NOT NULL UNIQUE,
        source_name TEXT,
        machine_id INTEGER,
        telescope_id INTEGER,
        src_raj TEXT,
        src_dej TEXT,
        az_start REAL,
        za_start REAL,
        data_type INTEGER,
        fch1 REAL,
        foff REAL,
        nchans INTEGER,
        nbeams INTEGER,
        ibeam INTEGER,
        nbits INTEGER,
        tstart REAL,
        tsamp REAL,
        nifs INTEGER,
        n_integrations INTEGER,
        dtype TEXT,
        shape_rows INTEGER,
        shape_cols INTEGER,
        freq_start_mhz REAL,
        freq_end_mhz REAL,
        stat_min REAL,
        stat_max REAL,
        stat_mean REAL,
        stat_std REAL,
        stat_median REAL,
        best_snr REAL,
        candidate_count INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS channels (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        observation_id INTEGER NOT NULL,
        channel INTEGER NOT NULL,
        frequency_mhz REAL,
        mean REAL,
        std REAL,
        max REAL,
        snr_score REAL,
        candidate INTEGER NOT NULL DEFAULT 0,
        FOREIGN KEY (observation_id)
            REFERENCES observations(id)
            ON DELETE CASCADE
    )
    """)

    cur.execute("""
    CREATE INDEX IF NOT EXISTS idx_channels_obs
    ON channels(observation_id)
    """)

    cur.execute("""
    CREATE INDEX IF NOT EXISTS idx_channels_candidate
    ON channels(observation_id, candidate)
    """)

    cur.execute("""
    CREATE INDEX IF NOT EXISTS idx_channels_frequency
    ON channels(observation_id, frequency_mhz)
    """)

    cur.execute("""
    CREATE INDEX IF NOT EXISTS idx_channels_snr
    ON channels(observation_id, snr_score DESC)
    """)

    cur.execute("""
    CREATE UNIQUE INDEX IF NOT EXISTS idx_channels_unique
    ON channels(observation_id, channel)
    """)


def export_sqlite(self):
    if self._data is None:
        self.tab_export.log_msg(f"{u.WARN} No data loaded")
        return
    path = "export/observation.db"
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    create_sqlite_tables(cur)
    filename = os.path.basename(self._wf.filename)
    cur.execute("SELECT id FROM observations WHERE source_file = ?", (filename,))
    if cur.fetchone():
        self.tab_export.log_msg(f"{u.WARN} Observation already present: {filename}")
        conn.close()
        return

    spectrum = np.mean(self._data, axis=0)
    std_per_channel = np.std(self._data, axis=0)
    max_per_channel = np.max(self._data, axis=0)

    snr_scores = u.compute_snr_scores(self._data)
    best_snr = u.compute_best_snr(self._data)

    header = self._wf.header if self._wf else {}

    cur.execute(
        """
    INSERT INTO observations (
        format_version,
        source_file,
        source_name,
        machine_id,
        telescope_id,
        src_raj,
        src_dej,
        az_start,
        za_start,
        data_type,
        fch1,
        foff,
        nchans,
        nbeams,
        ibeam,
        nbits,
        tstart,
        tsamp,
        nifs,
        n_integrations,
        dtype,
        shape_rows,
        shape_cols,
        freq_start_mhz,
        freq_end_mhz,
        stat_min,
        stat_max,
        stat_mean,
        stat_std,
        stat_median,
        best_snr,
        candidate_count
    )
    VALUES (
        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
    )
    """,
        (
            "1.0",
            filename,
            str(header.get("source_name", "")),
            int(header.get("machine_id", 0)),
            int(header.get("telescope_id", 0)),
            str(header.get("src_raj", "")),
            str(header.get("src_dej", "")),
            float(header.get("az_start", 0)),
            float(header.get("za_start", 0)),
            int(header.get("data_type", 0)),
            float(header.get("fch1", 0)),
            float(header.get("foff", 0)),
            int(header.get("nchans", 0)),
            int(header.get("nbeams", 0)),
            int(header.get("ibeam", 0)),
            int(header.get("nbits", 0)),
            float(header.get("tstart", 0)),
            float(header.get("tsamp", 0)),
            int(header.get("nifs", 0)),
            int(self._data.shape[0]),
            str(self._data.dtype),
            int(self._data.shape[0]),
            int(self._data.shape[1]),
            float(self._freqs[0]),
            float(self._freqs[-1]),
            float(np.min(self._data)),
            float(np.max(self._data)),
            float(np.mean(self._data)),
            float(np.std(self._data)),
            float(np.median(self._data)),
            best_snr,
            int(np.sum(snr_scores > 5)),
        ),
    )

    observation_id = cur.lastrowid

    rows = []
    for i in range(len(spectrum)):
        freq = float(self._freqs[i]) if self._freqs is not None else None
        score = float(snr_scores[i])
        rows.append(
            (
                observation_id,
                i,
                freq,
                float(spectrum[i]),
                float(std_per_channel[i]),
                float(max_per_channel[i]),
                score,
                1 if score > 5 else 0,
            )
        )

    cur.executemany(
        """
    INSERT INTO channels (
        observation_id,
        channel,
        frequency_mhz,
        mean,
        std,
        max,
        snr_score,
        candidate
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """,
        rows,
    )
    self.tab_export.log_msg(f"{u.OK} Observation inserted (ID {observation_id})")
    conn.commit()
    conn.close()
    self.tab_export.log_msg(f"{u.OK} SQLite database ready: {path}")
