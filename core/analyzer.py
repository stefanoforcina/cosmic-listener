import os

import core.utils as u
import numpy as np
from blimpy import Waterfall
from PySide6.QtWidgets import QMessageBox

# ----------------------------------------------------------
#  Manual analysis
# ----------------------------------------------------------


def analyze(self):
    index = self.tab_manual.combo_files.currentIndex()
    if index == -1:
        self.log(f"{u.WARN} No file selected")
        return
    file_path = self.tab_manual.combo_files.currentData()
    if not file_path:
        self.log(f"{u.WARN} Invalid file")
        return
    size = os.path.getsize(file_path)
    self.log(f"{u.FILE} Open: {file_path}")
    self.log(f"{u.SIZE} File size: {u.format_size(size)}")
    try:
        self._wf = Waterfall(file_path)
        self._data = self._wf.data
        if self._wf is None or self._data is None:
            self.log(f"{u.WARN} Invalid data loaded")
            return
        header = self._wf.header or {}
        tsamp = header.get("tsamp", 1.0)
        n_ints = self._data.shape[0]
        durata = tsamp * n_ints
        durata_str = u.format_time(durata)
        nchans = header.get("nchans")

        rows = self._data.shape[0]
        channels = header.get("nchans")

        if u.requires_downsampling(rows, channels):
            msg = QMessageBox()
            msg.setWindowTitle("Large Dataset Detected")
            msg.setIcon(QMessageBox.Icon.Information)
            msg.setText(
                "This dataset is larger than the recommended processing limits."
            )
            msg.setInformativeText(
                f"Channels: {channels:,}\n"
                f"Integrations: {rows:,}\n\n"
                "To keep Cosmic Listener responsive, some plots and analyses "
                "will automatically use a reduced version of the dataset.\n\n"
                "The original data remains unchanged."
            )
            msg.setStandardButtons(QMessageBox.StandardButton.Close)
            msg.exec()

        rows = self._data.shape[0]
        t, sb, ch = self._data.shape
        self.log(f"{u.TIME} Observation duration: {durata_str}")
        self.log(f"{u.INFO} Sampling time: {tsamp:.6f} s")
        self.log(f"{u.INFO} Number of integrations: {rows}")
        self.log(f"{u.INFO} Channels (header): {nchans}")
        self.log(f"{u.INFO} Raw data shape: time={t}, subbands={sb}, channels={ch}")
        self.log(f"{u.INFO} Data type: {self._data.dtype}")
    except Exception as e:
        self.log(f"{u.WARN} Error opening file: {e}")
        return

    # Calculate frequencies
    try:
        fch1 = self._wf.header["fch1"]
        foff = self._wf.header["foff"]
        nchans = self._wf.header["nchans"]
        freqs = np.arange(nchans) * foff + fch1
        self._freqs = freqs
        self.log(
            f"{u.OK} Frequencies computed: {freqs.shape} — from {freqs[0]:.4f} to {freqs[-1]:.4f} MHz"
        )

    except Exception as e:
        self.log(f"{u.WARN} Frequencies not available: {e}")
        freqs = None
        self._freqs = None

    # Normalize data
    if self._data.ndim == 1:
        self._data = np.expand_dims(self._data, axis=0)
    elif self._data.ndim == 3:
        self._data = self._data[:, 0, :]

    best_snr = u.compute_best_snr(self._data)

    self.log(f"{u.OK} Final dataset: {self._data.shape}")
    tsamp = self._wf.header.get("tsamp", 1.0)

    # UI
    self.log(f"{u.RESULT} Updating header")
    size = os.path.getsize(file_path)
    size_str = u.format_size(size)
    n_ints = self._data.shape[0]
    tsamp = self._wf.header.get("tsamp", 1.0)
    durata = tsamp * n_ints
    durata_str = u.format_time(durata)
    self.tab_manual.populate(self._wf.header, file_path, size_str, durata_str, freqs)
    ra = self._wf.header.get("src_raj")
    dec = self._wf.header.get("src_dej")
    if ra is not None and dec is not None:
        self.tab_target.update_target(ra, dec)
    self.log(f"{u.STATS} Computing statistics")
    self.tab_stats.populate(self._data, freqs, best_snr)
    self.log(f"{u.PLOT} Generating plots")
    self.tab_plots.populate(self._data, freqs, tsamp)
    self.log(f"{u.SEARCH} Ready for signal detection (go to the Signals tab)")
    self.tab_signal.set_data(self._data, freqs)
    self.log(f"{u.OK} Analysis completed")


# ----------------------------------------------------------
#  Automatic analysis
# ----------------------------------------------------------


def analyze_file(self, file_path):
    self.is_auto = True
    try:
        wf = Waterfall(file_path)
        data = wf.data
        if data.ndim == 1:
            data = np.expand_dims(data, axis=0)
        elif data.ndim == 3:
            data = data[:, 0, :]
        data = data.astype(float)

        best_signal = u.compute_best_snr(data)
        max_val = float(np.max(data))

        if best_signal > 10:
            star = u.STAR
            status = "strong"
        elif best_signal > 5:
            star = u.WARN
            status = "weak"
        else:
            star = "-"
            status = "noise"
        # Frequency and timestamp
        freq = wf.header.get("fch1", None)
        time = wf.header.get("tstart", None)

        # Drift rate
        spectrum = np.mean(data, axis=0)
        peak = np.argmax(spectrum)
        # Window around the peak
        window = 5
        start = max(0, peak - window)
        end = min(data.shape[1], peak + window)
        sub = data[:, start:end]
        # Peak over time within the window
        peaks = np.argmax(sub, axis=1) + start
        tsamp = wf.header.get("tsamp", 1.0)
        foff = wf.header.get("foff", 1.0)
        freqs = peaks * foff
        drift = (freqs[-1] - freqs[0]) / (len(freqs) * tsamp) if len(freqs) > 1 else 0.0
        size = os.path.getsize(file_path) / (1024 * 1024)
        return {
            "file": os.path.basename(file_path),
            "size": round(size, 1),
            "signal": float(max_val),
            "snr": best_signal,
            "frequency": float(freq) if freq else None,
            "timestamp": str(time) if time else None,
            "star": star,
            "drift": float(drift),
            "status": status,
        }
    except Exception:
        return None


def rileva(data, soglia_sigma, min_canali, freqs):
    spectrum = np.mean(data, axis=0)
    media = np.mean(spectrum)
    std = np.std(spectrum)
    soglia = media + soglia_sigma * std

    # Find channels above threshold
    sopra = np.where(spectrum > soglia)[0]

    # Group consecutive channels
    gruppi = []
    if len(sopra) > 0:
        gruppo_corrente = [sopra[0]]
        for idx in sopra[1:]:
            if idx == gruppo_corrente[-1] + 1:
                gruppo_corrente.append(idx)
            else:
                gruppi.append(gruppo_corrente)
                gruppo_corrente = [idx]
        gruppi.append(gruppo_corrente)

    # Filter by min_channels
    gruppi = [g for g in gruppi if len(g) >= min_canali]
    best_group = None
    best_snr = float("-inf")
    for i, g in enumerate(gruppi):
        if len(g) < 2:
            continue
        snr = (np.max(spectrum[g]) - media) / std
        if snr > 100:
            continue
        ch_start = g[0]
        ch_end = g[-1]
        drift = compute_drift(data, ch_start, ch_end)
        is_best = (snr > 20) and (len(g) >= 5)
        if is_best and snr > best_snr:
            best_snr = snr
            best_group = g
    lines = []
    lines.append(
        f"Threshold: {soglia:.4f}  (mean={media:.4f}, std={std:.4f}, {soglia_sigma}σ)"
    )
    count_valid = 0
    lines.append(f"{u.BEST} = best candidate")
    lines.append(f"{u.STAR} = strong candidate")
    lines.append("")
    for i, g in enumerate(gruppi):
        ch_start = g[0]
        ch_end = g[-1]
        if len(g) < 2:
            continue
        snr = (np.max(spectrum[g]) - media) / std
        if snr > 100:
            continue
        drift = compute_drift(data, ch_start, ch_end)
        is_best = (snr > 20) and (len(g) >= 5) and (abs(drift) > 0.01)
        if g == best_group:
            symbol = f"{u.BEST} "
        elif is_best:
            symbol = f"{u.STAR} "
        else:
            symbol = "   "
        drift_info = ""
        if abs(drift) > 0.01:
            drift_info = f"  drift: {drift:.3f}"
        freq_info = ""
        if freqs is not None:
            f1 = freqs[ch_start]
            f2 = freqs[ch_end]
            freq_info = f"  Freq: {f1:.4f} - {f2:.4f} MHz"
        count_valid += 1
        lines.append(
            f"{symbol}[{i + 1:3d}] Channels {ch_start}-{ch_end} "
            f"(width: {len(g)} ch)  SNR: {snr:.2f}{drift_info}{freq_info}"
        )
    lines.insert(1, f"Detected signals: {count_valid}")
    return "\n".join(lines), gruppi, best_group, soglia


def compute_drift(data, ch_start, ch_end):
    ys = []
    xs = []
    n_time = data.shape[0]
    for t in range(n_time):
        row = data[t, ch_start:ch_end]
        if row.size == 0:
            continue
        peak = np.argmax(row)
        xs.append(ch_start + peak)
        ys.append(t)
    if len(xs) < 2:
        return 0.0
    coef = np.polyfit(ys, xs, 1)
    return coef[0]
