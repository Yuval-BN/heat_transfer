import csv
from pathlib import Path

import numpy as np
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QFileDialog,
    QHBoxLayout,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class GraphWindow(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.setWindowTitle("Temperature Graph")
        self.setObjectName("graphWindow")

        self.figure = Figure(facecolor="#eeeeee")
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.ax = self.figure.add_subplot(111)
        self.ax.set_facecolor("#f8f8f8")
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.ax.grid(True)

        self.body_selector = QComboBox()
        self.body_selector.setObjectName("bodySelector")
        self.body_selector.addItems(["Body 1", "Body 2"])

        self.plot_button = QPushButton("Plot Temperature")
        self.plot_button.setObjectName("plotButton")

        self.clear_button = QPushButton("Clear All")
        self.clear_button.setObjectName("clearButton")

        self.export_button = QPushButton("Export to csv")
        self.export_button.setObjectName("exportButton")

        control_bar = QHBoxLayout()
        control_bar.addWidget(self.body_selector)
        control_bar.addWidget(self.plot_button)
        control_bar.addWidget(self.clear_button)
        control_bar.addWidget(self.export_button)
        control_bar.addStretch()

        layout = QVBoxLayout(self)
        layout.addWidget(self.canvas, 1)
        layout.addLayout(control_bar)

        stylesheet_path = Path(__file__).with_name("style.qss")
        self.setStyleSheet(stylesheet_path.read_text(encoding="utf-8"))

        self.plot_button.clicked.connect(self.plot_temperature)
        self.clear_button.clicked.connect(self.clear_all)
        self.export_button.clicked.connect(self.export_to_csv)

    def plot_temperature(self):
        selected = self.body_selector.currentText()

        if selected == "Body 1":
            temps = self.main_window.body1_temperatures
        else:
            temps = self.main_window.body2_temperatures

        self.ax.plot(self.main_window.time_list, temps, label=selected)
        self.ax.legend()
        self.canvas.draw()

    def clear_all(self):
        self.ax.clear()
        self.ax.set_facecolor("#f8f8f8")
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.ax.grid(True)
        self.canvas.draw()

    def export_to_csv(self):
        if self.main_window is None:
            return

        time_list = self.main_window.time_list
        body1_temperatures = self.main_window.body1_temperatures
        body2_temperatures = self.main_window.body2_temperatures
        if not time_list or not body1_temperatures or not body2_temperatures:
            return

        filename, _ = QFileDialog.getSaveFileName(
            self, "Export to CSV", "", "CSV Files (*.csv)"
        )
        if not filename:
            return

        with open(filename, "w", encoding="utf-8", newline="") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(
                ["Time (s)", "Body 1 Temperature (°C)", "Body 2 Temperature (°C)"]
            )
            writer.writerows(
                zip(time_list, body1_temperatures, body2_temperatures)
            )

        QDesktopServices.openUrl(QUrl.fromLocalFile(filename))


if __name__ == "__main__":
    app = QApplication([])
    window = GraphWindow()
    window.show()
    app.exec()