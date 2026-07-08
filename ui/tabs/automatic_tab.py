import json
import os

import core.utils as u
import requests
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QCompleter,
    QDoubleSpinBox,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QSizePolicy,
    QSpinBox,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


class AutomaticAnalysisTab(QWidget):
    def __init__(self, start_callback, log_callback, parent=None):
        super().__init__(parent)
        self.log_global = log_callback

        main_layout = QVBoxLayout()
        group = QGroupBox("Search .fil file parameters")
        group_layout = QVBoxLayout()
        row_tel = QHBoxLayout()

        self.progress = QProgressBar()
        self.progress.setVisible(False)
        self.progress.setMinimum(0)
        self.progress.setMaximum(100)

        # Row (Telescope - file type)
        server_map = {
            "GBT": "Breakthrough Listen at Green Bank",
            "Parkes": "Breakthrough Listen at Parkes",
            "APF": "Automated Planet Finder",
        }
        r = requests.get("http://seti.berkeley.edu/opendata/api/list-telescopes")
        data = r.json()
        row_tel.addWidget(QLabel("Telescope"))
        self.server_select = QComboBox()
        self.server_select.setFixedWidth(500)
        self.server_select.addItem("All", "")
        for item in data:
            if isinstance(item, list):
                code = item[0]
            else:
                code = item
            code = str(code)
            name = server_map.get(code, code)
            if code == "APF":
                self.server_select.addItem(f"{name} {u.WARN}", code)
            else:
                self.server_select.addItem(name, code)
        self.server_select.currentIndexChanged.connect(self.on_telescope_changed)
        row_tel.addWidget(self.server_select)

        # File type
        r = requests.get("http://seti.berkeley.edu/opendata/api/list-file-types")
        file_types = r.json()
        row_tel.addSpacing(20)
        row_tel.addWidget(QLabel("File type"))
        self.file_type_select = QComboBox()
        self.file_type_select.addItem("All", "")
        self.file_type_select.setFixedWidth(200)
        for ft in file_types:
            if isinstance(ft, list):
                ft = ft[0]
            else:
                ft = ft
            ft = str(ft)
            if ft != "filterbank":
                self.file_type_select.addItem(f"{ft} {u.WARN}", ft)
            else:
                self.file_type_select.addItem(ft, ft)
        row_tel.addWidget(self.file_type_select)
        self.file_type_select.currentIndexChanged.connect(self.on_file_type_changed)
        row_tel.addStretch()
        group_layout.addLayout(row_tel)
        self.setLayout(group_layout)

        # Row 1 (file - size - target)
        row = QHBoxLayout()
        row.addWidget(QLabel("Number of files"))
        self.input_num = QSpinBox()
        self.input_num.setRange(0, 1000)
        self.input_num.setFixedWidth(60)
        self.input_num.setValue(0)
        row.addWidget(self.input_num)
        row.addSpacing(15)
        row.addWidget(QLabel("Min file size [MB]"))
        self.input_size_min = QSpinBox()
        self.input_size_min.setRange(0, 200000)
        self.input_size_min.setFixedWidth(80)
        self.input_size_min.setValue(0)
        row.addWidget(self.input_size_min)
        row.addSpacing(15)
        row.addWidget(QLabel("Max file size [MB]"))
        self.input_size_max = QSpinBox()
        self.input_size_max.setRange(0, 200000)
        self.input_size_max.setFixedWidth(80)
        self.input_size_max.setValue(0)
        row.addWidget(self.input_size_max)
        row.addSpacing(15)
        row.addWidget(QLabel("Target name"))
        self.target_input = QComboBox()
        self.target_input.setEditable(True)
        self.target_input.setFixedWidth(250)
        row.addWidget(self.target_input)
        cache_file = u.TARGET_FILE
        if os.path.exists(cache_file):
            with open(cache_file, "r") as f:
                clean_targets = json.load(f)
        else:
            r = requests.get("http://seti.berkeley.edu/opendata/api/list-targets")
            targets = r.json()
            clean_targets = []
            for t in targets:
                if isinstance(t, list):
                    t = t[0]
                clean_targets.append(str(t))
            with open(cache_file, "w") as f:
                json.dump(clean_targets, f)
        completer = QCompleter(clean_targets)
        completer.setCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        completer.setFilterMode(Qt.MatchFlag.MatchContains)
        self.target_input.setCompleter(completer)

        row.addSpacing(15)
        self.data_type = QComboBox()
        self.data_type.addItems(["All", "Fine", "Mid", "Time"])
        row.addWidget(QLabel("Data Type"))
        row.addWidget(self.data_type)
        row.addSpacing(15)
        self.quality = QComboBox()
        self.quality.addItems(["All", "A", "B", "C", "F", "Ungraded"])
        row.addWidget(QLabel("Quality"))
        row.addWidget(self.quality)
        row.addStretch()
        group_layout.addLayout(row)

        # Row 2 (RA + DEC + Radius)
        coords_row = QHBoxLayout()
        coords_row.addWidget(QLabel("Center Right Ascension [degrees]"))
        self.ra_input = QDoubleSpinBox()
        self.ra_input.setRange(0, 360)
        self.ra_input.setDecimals(6)
        self.ra_input.setFixedWidth(120)
        coords_row.addWidget(self.ra_input)
        coords_row.addSpacing(15)
        coords_row.addWidget(QLabel("Center Declination [degrees]"))
        self.dec_input = QDoubleSpinBox()
        self.dec_input.setRange(-90, 90)
        self.dec_input.setDecimals(6)
        self.dec_input.setFixedWidth(120)
        coords_row.addWidget(self.dec_input)
        coords_row.addSpacing(15)
        coords_row.addWidget(QLabel("Radius [degrees]"))
        self.radius_input = QDoubleSpinBox()
        self.radius_input.setRange(0, 180)
        self.radius_input.setDecimals(3)
        self.radius_input.setFixedWidth(100)
        coords_row.addWidget(self.radius_input)
        coords_row.addStretch()
        group_layout.addLayout(coords_row)

        # Row 3 (MJD)
        time_row = QHBoxLayout()
        time_row.addWidget(QLabel("Start Time [MJD]"))
        self.mjd_input = QDoubleSpinBox()
        self.mjd_input.setRange(0, 200000)
        self.mjd_input.setDecimals(6)
        self.mjd_input.setFixedWidth(150)
        time_row.addWidget(self.mjd_input)
        time_row.addSpacing(15)
        time_row.addWidget(QLabel("End Time [MJD]"))
        self.mjd_range = QDoubleSpinBox()
        self.mjd_range.setRange(0, 200000)
        self.mjd_range.setDecimals(6)
        self.mjd_range.setFixedWidth(150)
        time_row.addWidget(self.mjd_range)
        time_row.addStretch()
        group_layout.addLayout(time_row)

        # Row 4 (Freq)
        freq_row = QHBoxLayout()
        freq_row.addWidget(QLabel("Min Frequency [MHz]"))
        self.freq_input = QDoubleSpinBox()
        self.freq_input.setRange(0, 10000)
        self.freq_input.setDecimals(6)
        self.freq_input.setFixedWidth(150)
        freq_row.addWidget(self.freq_input)
        freq_row.addSpacing(15)
        freq_row.addWidget(QLabel("Max Frequency [MHz]"))
        self.freq_range = QDoubleSpinBox()
        self.freq_range.setRange(0, 5000)
        self.freq_range.setDecimals(6)
        self.freq_range.setFixedWidth(150)
        freq_row.addWidget(self.freq_range)
        freq_row.addStretch()
        group_layout.addLayout(freq_row)

        # Button
        btn_row = QHBoxLayout()
        btn_row.setContentsMargins(0, 8, 0, 0)
        btn_row.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.btn_start = QPushButton(f"{u.RUN} Start download and analyze")
        self.btn_start.clicked.connect(start_callback)
        self.btn_start.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        btn_row.addWidget(self.btn_start)
        group_layout.addLayout(btn_row)

        group.setLayout(group_layout)
        main_layout.addWidget(group)
        self.setLayout(main_layout)

        # Log
        main_layout.addWidget(self.progress)
        main_layout.addWidget(QLabel("Activity Log:"))
        self.log = QTextEdit()
        self.log.setReadOnly(True)
        main_layout.addWidget(self.log)
        self.setLayout(main_layout)

    def on_telescope_changed(self):
        telescope = self.server_select.currentData()
        if telescope == "APF":
            if not hasattr(self, "_warned_apf"):
                self.log.append(
                    f"{u.WARN} Selected telescope (APF) does not provide filterbank (.fil) files."
                )
                self._warned_apf = True

    def on_file_type_changed(self):
        file_type = self.file_type_select.currentData()

        if file_type != "filterbank":
            self.log.append(f"{u.WARN} Selected file type is not supported (.fil only)")

    # Build query
    def build_params(self):
        params = {}
        # Target
        target = self.target_input.currentText().strip()
        if target:
            params["target"] = target
        else:
            params["target"] = ""

        # Telescope (server → API)
        telescope = self.server_select.currentData()
        if telescope:
            params["telescopes"] = telescope
        else:
            all_telescopes = []

            for i in range(self.server_select.count()):
                data = self.server_select.itemData(i)
                if data:  # salta "All" che è ""
                    all_telescopes.append(data)
            params["telescopes"] = ",".join(all_telescopes)

        # File type
        file_type = self.file_type_select.currentData()
        if file_type:
            params["file-types"] = file_type
        else:
            all_types = []
            for i in range(self.file_type_select.count()):
                data = self.file_type_select.itemData(i)
                if data:  # salta "All"
                    all_types.append(data)
            params["file-types"] = ",".join(all_types)
        # Validate file size range
        if (
            self.input_size_max.value() > 0
            and self.input_size_min.value() > self.input_size_max.value()
        ):
            QMessageBox.warning(
                self,
                "Invalid file size range",
                "Minimum file size cannot be greater than maximum file size.",
            )
            return None
        # Limit
        params["limit"] = 500
        # Minimum file size (MB → GB)
        if self.input_size_min.value() > 0:
            min_gb = self.input_size_min.value() / 1024
            params["minSize"] = round(min_gb, 3)
        # Maximum file size (MB → GB)
        if self.input_size_max.value() > 0:
            max_gb = self.input_size_max.value() / 1024
            params["maxSize"] = round(max_gb, 3)
        # Data type
        data_type = self.data_type.currentText()
        if data_type != "All":
            params["data-type"] = data_type
        else:
            all_types = []
            for i in range(self.data_type.count()):
                text = self.data_type.itemText(i)
                if text != "All":
                    all_types.append(text)
            params["data-type"] = ",".join(all_types)
        # Quality
        quality = self.quality.currentText()
        if quality != "All":
            params["quality"] = quality
        else:
            all_quality = []
            for i in range(self.quality.count()):
                text = self.quality.itemText(i)
                if text != "All":
                    all_quality.append(text)
            params["quality"] = ",".join(all_quality)
        # Position (only if radius > 0)
        if self.radius_input.value() > 0:
            params["pos-ra"] = self.ra_input.value()
            params["pos-dec"] = self.dec_input.value()
            params["pos-rad"] = self.radius_input.value()
        # Time
        if self.mjd_input.value() > 0:
            params["time-start"] = self.mjd_input.value()
        if self.mjd_range.value() > 0:
            params["time-end"] = self.mjd_range.value()
        # Frequency
        if self.freq_input.value() > 0:
            params["freq-start"] = self.freq_input.value()
        if self.freq_range.value() > 0:
            params["freq-end"] = self.freq_range.value()
        return params
