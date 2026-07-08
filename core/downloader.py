import os

import core.utils as u
import requests
from core.analyzer import analyze_file
from core.utils import load_downloaded, save_downloaded
from PySide6.QtWidgets import QApplication


def start_download(self):
    params = self.tab_auto.build_params()
    self.tab_auto.log.append(f"{u.SEARCH} Params: {params}")
    QApplication.processEvents()
    url = "http://seti.berkeley.edu/opendata/api/query-files"
    try:
        r = requests.get(url, params=params, timeout=10)
        data = r.json()
    except Exception as e:
        self.tab_auto.log.append(f"{u.ERR} Request error: {e}")
        QApplication.processEvents()
        return
    if data.get("result") != "success":
        self.tab_auto.log.append(f"{u.ERR} API error")
        QApplication.processEvents()
        return
    files = data.get("data", [])
    total = len(files)
    max_size = self.tab_auto.input_size_max.value()
    min_size = self.tab_auto.input_size_min.value()
    max_files = self.tab_auto.input_num.value()
    downloaded_set = load_downloaded()
    os.makedirs("downloads", exist_ok=True)
    count = 0
    for i, file in enumerate(files, start=1):
        file_url = file["url"]
        filename = file_url.split("/")[-1]
        real_size = file.get("size", 0) / (1024 * 1024)
        # Too small
        if min_size > 0 and real_size < min_size:
            self.tab_auto.log.append(
                f"{i}/{total} {u.WARN} Too small ({filename} | {real_size:.1f} MB)"
            )
            QApplication.processEvents()
            continue
        # Too large
        if max_size > 0 and real_size > max_size:
            self.tab_auto.log.append(
                f"{i}/{total} {u.WARN} Too large ({filename} | {real_size:.1f} MB)"
            )
            QApplication.processEvents()
            continue
        # Duplicate
        if filename in downloaded_set:
            self.tab_auto.log.append(
                f"{i}/{total} {u.DUP} Duplicate ({filename} | {real_size:.1f} MB)"
            )
            QApplication.processEvents()
            continue
        # Limit file
        if max_files > 0 and count >= max_files:
            break
        # Download start
        self.tab_auto.log.append(
            f"{i}/{total} {u.DOWNL} Download + analisys ({filename} | {real_size:.1f} MB)"
        )
        QApplication.processEvents()
        try:
            r = requests.get(file_url, stream=True)
        except Exception:
            self.tab_auto.log.append(f"{i}/{total} {u.ERR} Error ({filename})")
            QApplication.processEvents()
            continue
        if r.status_code != 200:
            self.tab_auto.log.append(f"{i}/{total} {u.ERR} Error ({filename})")
            QApplication.processEvents()
            continue
        path = os.path.join("downloads", filename)
        total_size = int(r.headers.get("content-length", 0))
        downloaded = 0
        # Show progress bar
        self.tab_auto.progress.setVisible(True)
        self.tab_auto.progress.setValue(0)
        with open(path, "wb") as f:
            for chunk in r.iter_content(8192):
                if not chunk:
                    continue
                f.write(chunk)
                downloaded += len(chunk)
                if total_size > 0:
                    percent = int(downloaded / total_size * 100)
                    self.tab_auto.progress.setValue(percent)
                    QApplication.processEvents()
        # Hide progress bar
        self.tab_auto.progress.setValue(100)
        self.tab_auto.progress.setVisible(False)
        QApplication.processEvents()
        # Save download
        save_downloaded(filename)
        downloaded_set.add(filename)
        # Analyze
        result = analyze_file(self, path)
        if result:
            self.tab_results.add_result(result)
            # Local LOG (Automatic Tab)
            self.tab_auto.log.append(
                f"{i}/{total} {u.OK} OK ({filename} | {real_size:.1f} MB)"
            )
            QApplication.processEvents()
            # Global LOG (only downloaded file)
            self.log(f"{u.OK} {filename} | {real_size:.1f} MB")
        count += 1
