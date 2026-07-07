import core.utils as u
import numpy as np
from PySide6.QtWidgets import (
    QGroupBox,
    QLabel,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)
from ui.widgets.plot_canvas import PlotCanvas


class PlotsTab(QWidget):
    def __init__(self, viewer, tabs):
        super().__init__()
        self.viewer = viewer
        self.tabs = tabs
        layout = QVBoxLayout()
        self._spectrum = None
        self._freqs = None
        self._x_spectrum = None
        self._curve = None
        self._t = None
        self._hist_counts = None
        self._hist_bins = None

        # Waterfall
        grp_wf = QGroupBox("Waterfall Plot")
        vbox_wf = QVBoxLayout()
        self.canvas_waterfall = PlotCanvas(figsize=(8, 3))
        vbox_wf.addWidget(self.canvas_waterfall)
        self.label_info = QLabel("Move the mouse over the plot")
        vbox_wf.addWidget(self.label_info)
        grp_wf.setLayout(vbox_wf)
        self.canvas_waterfall.mpl_connect("motion_notify_event", self.on_move)

        # Mean Spectrum
        grp_sp = QGroupBox("Mean Spectrum (Power vs Frequency)")
        vbox_sp = QVBoxLayout()
        self.canvas_spectrum = PlotCanvas(figsize=(8, 3))
        vbox_sp.addWidget(self.canvas_spectrum)
        self.label_spectrum = QLabel("Move the mouse over the spectrum")
        vbox_sp.addWidget(self.label_spectrum)
        grp_sp.setLayout(vbox_sp)
        self.canvas_spectrum.mpl_connect("motion_notify_event", self.on_move_spectrum)

        # Light Curve
        grp_cl = QGroupBox("Light Curve (Power vs Time)")
        vbox_cl = QVBoxLayout()
        self.canvas_light_curve = PlotCanvas(figsize=(8, 3))
        vbox_cl.addWidget(self.canvas_light_curve)
        self.label_light_curve = QLabel("Move the mouse over the light curve")
        vbox_cl.addWidget(self.label_light_curve)
        grp_cl.setLayout(vbox_cl)
        self.canvas_light_curve.mpl_connect(
            "motion_notify_event", self.on_move_light_curve
        )

        # Histogram
        grp_hist = QGroupBox("Value Distribution Histogram")
        vbox_hist = QVBoxLayout()
        self.canvas_hist = PlotCanvas(figsize=(8, 3))
        vbox_hist.addWidget(self.canvas_hist)
        self.label_hist = QLabel("Move the mouse over the histogram")
        vbox_hist.addWidget(self.label_hist)
        grp_hist.setLayout(vbox_hist)
        self.canvas_hist.mpl_connect("motion_notify_event", self.on_move_hist)

        # Scroll container for all plots
        scroll_widget = QWidget()
        scroll_layout = QVBoxLayout(scroll_widget)
        scroll_layout.addWidget(grp_wf)
        scroll_layout.addWidget(grp_sp)
        scroll_layout.addWidget(grp_cl)
        scroll_layout.addWidget(grp_hist)

        scroll = QScrollArea()
        scroll.setWidget(scroll_widget)
        scroll.setWidgetResizable(True)

        # Events
        self.canvas_waterfall.mpl_connect("button_press_event", self.on_click_waterfall)
        self.canvas_spectrum.mpl_connect("button_press_event", self.on_click_spectrum)
        self.canvas_light_curve.mpl_connect(
            "button_press_event", self.on_click_light_curve
        )
        self.canvas_hist.mpl_connect("button_press_event", self.on_click_hist)

        layout.addWidget(scroll)
        self.setLayout(layout)

    def on_click_waterfall(self, event):
        if not event.inaxes:
            return
        self.viewer.show_waterfall(self._data_display, self._vmin, self._vmax)
        self.tabs.setCurrentWidget(self.viewer)

    def on_click_spectrum(self, event):
        if not event.inaxes:
            return
        print("Click on the spectrum")

    def on_click_light_curve(self, event):
        if not event.inaxes:
            return
        print("Click on the light curve")

    def on_click_hist(self, event):
        if not event.inaxes:
            return
        print("Click on the histogram")

    def on_move(self, event):
        if not event.inaxes:
            return
        if event.xdata is None or event.ydata is None:
            return
        x = event.xdata
        y = event.ydata
        if self._x_spectrum is not None and self._spectrum is not None:
            idx = np.abs(self._x_spectrum - x).argmin()
            # Update spectrum line
            self.vline.set_xdata([self._x_spectrum[idx], self._x_spectrum[idx]])
            self.canvas_spectrum.draw_idle()
            power = self._spectrum[idx]
            if self._freqs is not None:
                freq = self._freqs[idx]
                self.label_spectrum.setText(
                    f"Frequency: {freq:.2f} MHz | Power: {power:.2f}"
                )
            else:
                self.label_spectrum.setText(f"Channel: {idx} | Power: {power:.2f}")
        if self._t is not None and self._curve is not None:
            idx_t = np.abs(self._t - y).argmin()
            if 0 <= idx_t < len(self._curve):
                time = self._t[idx_t]
                power = self._curve[idx_t]
                # Update point
                self.point_luce.set_data([time], [power])
                self.canvas_light_curve.draw_idle()
                self.label_light_curve.setText(
                    f"Time: {time:.2f} s | Power: {power:.2f}"
                )
                self.label_info.setText(f"Frequency: {x:.2f} MHz | Time: {y:.2f} s")
        # crosshair
        self.vline_wf.set_xdata([x, x])
        self.hline.set_ydata([y, y])
        # point
        self.point_wf.set_data([x], [y])
        self.canvas_waterfall.draw_idle()

    def on_move_spectrum(self, event):
        if not event.inaxes:
            return
        if event.xdata is None:
            return
        if self._spectrum is None:
            return
        # Find nearest index
        idx = np.abs(self._x_spectrum - event.xdata).argmin()
        power = self._spectrum[idx]
        if self._freqs is not None:
            freq = self._freqs[idx]
            text = f"Frequency: {freq:.2f} MHz | Power: {power:.2f}"
        else:
            text = f"Channel: {idx} | Power: {power:.2f}"
        self.label_spectrum.setText(text)
        self.vline.set_xdata([event.xdata, event.xdata])
        self.canvas_spectrum.draw_idle()

    def on_move_light_curve(self, event):
        if not event.inaxes:
            return
        if event.xdata is None:
            return
        if self._curve is None or self._t is None:
            return
        idx = np.abs(self._t - event.xdata).argmin()
        power = self._curve[idx]
        time = self._t[idx]
        self.label_light_curve.setText(f"Time: {time:.2f} s | Power: {power:.2f}")
        self.point_luce.set_data([time], [power])
        self.canvas_light_curve.draw_idle()

    def on_move_hist(self, event):
        if not event.inaxes:
            return
        if event.xdata is None:
            return
        if self._hist_counts is None or self._hist_bins is None:
            return
        # trova bin corretto
        idx = np.searchsorted(self._hist_bins, event.xdata) - 1
        if idx < 0 or idx >= len(self._hist_counts):
            return
        count = self._hist_counts[idx]
        val = event.xdata
        self.label_hist.setText(f"Value: {val:.2f} | Count: {count:.0f}")

    def populate(self, data: np.ndarray, freqs: np.ndarray = None, tsamp: float = 1.0):
        self._data = data

        # Waterfall
        ax = self.canvas_waterfall.get_ax()
        # Downsample time axis
        step_time = max(1, data.shape[0] // u.MAX_TIME_POINTS)
        data_small = data[::step_time, :]
        # Downsample frequency axis
        step_freq = max(1, data_small.shape[1] // u.MAX_WATERFALL_POINTS)
        data_small = data_small[:, ::step_freq]
        data_log = 10 * np.log10(np.abs(data_small) + 1e-6)
        self._data_display = data_log
        self._vmin = np.percentile(data_log, 5)
        self._vmax = np.percentile(data_log, 95)
        im = ax.imshow(
            data_log,
            aspect="auto",
            cmap="viridis",
            origin="upper",
            vmin=self._vmin,
            vmax=self._vmax,
        )

        # Crosshair
        self.hline = ax.axhline(y=0, color="red", linewidth=0.8, alpha=0.7)
        self.vline_wf = ax.axvline(x=0, color="red", linewidth=0.8, alpha=0.7)

        # Point
        (self.point_wf,) = ax.plot([], [], "ro", markersize=4)

        ax.set_xlabel("Frequency [MHz]")
        ax.set_ylabel("Time [s]")
        ax.set_title("Waterfall")
        self.canvas_waterfall.draw()

        # Mean spectrum
        ax = self.canvas_spectrum.get_ax()
        step = max(1, data.shape[1] // u.MAX_PLOT_POINTS)
        data_small = data[:, ::step]
        spectrum = np.mean(data_small, axis=0)
        self._spectrum = spectrum
        if freqs is not None:
            freqs_small = freqs[::step]
            self._freqs = freqs_small
            x = freqs_small
        else:
            self._freqs = None
            x = np.arange(len(spectrum))
        self._x_spectrum = x
        ax.plot(x, spectrum, linewidth=0.8, color="cyan")
        self.vline = ax.axvline(x=0, color="red", linewidth=1, alpha=0.7)
        ax.set_xlabel("Frequency [MHz]" if freqs is not None else "Channel")
        ax.set_ylabel("Mean Power")
        ax.set_title("Mean Spectrum")
        ax.grid(True, alpha=0.3)
        self.canvas_spectrum.draw()

        # Light curve
        ax = self.canvas_light_curve.get_ax()
        curva = np.mean(data, axis=1)
        t = np.arange(len(curva)) * tsamp
        self._curve = curva
        self._t = t
        ax.plot(t, curva, linewidth=0.8, color="orange")
        (self.point_luce,) = ax.plot([], [], "ro")
        ax.set_xlabel("Time [s]")
        ax.set_ylabel("Mean Power")
        ax.set_title("Light Curve")
        ax.grid(True, alpha=0.3)
        self.canvas_light_curve.draw()

        # Histogram
        ax = self.canvas_hist.get_ax()
        step = max(1, data.shape[1] // u.MAX_PLOT_POINTS)
        data_small = data[:, ::step]
        flat = data_small.flatten()
        counts, bins, _ = ax.hist(flat, bins=200, color="steelblue", edgecolor="none")
        self._hist_counts = counts
        self._hist_bins = bins
        ax.set_xlabel("Value")
        ax.set_ylabel("Count")
        ax.set_title("Value Distribution")
        ax.grid(True, alpha=0.3)
        self.canvas_hist.draw()
