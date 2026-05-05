from PySide6.QtWidgets import (
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)


class ResultsTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        self.table = QTableWidget(0, 9)
        self.table.setHorizontalHeaderLabels(
            [
                "File",
                "Signal",
                "Level",
                "Size (MB)",
                "Frequency",
                "SNR",
                "Drift rate",
                "Timestamp",
                "Status",
            ]
        )
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)
        self.setLayout(layout)

    def add_result(self, result):
        row = self.table.rowCount()
        self.table.insertRow(row)
        self.table.setItem(row, 0, QTableWidgetItem(result["file"]))
        self.table.setItem(row, 1, QTableWidgetItem(str(result["signal"])))
        self.table.setItem(row, 2, QTableWidgetItem(result["star"]))
        self.table.setItem(
            row,
            3,
            QTableWidgetItem(
                f"{result['size']:.1f}" if result.get("size") is not None else "-"
            ),
        )
        self.table.setItem(row, 4, QTableWidgetItem(str(result.get("frequency", "-"))))
        self.table.setItem(
            row,
            5,
            QTableWidgetItem(
                str(result["snr"]) if result.get("snr") is not None else "-"
            ),
        )
        self.table.setItem(
            row,
            6,
            QTableWidgetItem(
                str(result["drift"]) if result.get("drift") is not None else "-"
            ),
        )
        self.table.setItem(row, 7, QTableWidgetItem(result.get("timestamp", "-")))
        self.table.setItem(row, 8, QTableWidgetItem(result.get("status", "valid")))
