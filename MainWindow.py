from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QSlider, QWidget

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Heat Transfer")

        layout = QHBoxLayout(self)

        color_box = QWidget()
        color_box.setMinimumSize(300, 200)
        color_box.setStyleSheet(
            "background-color: rgb(255, 0, 0); border: 1px solid black;"
        )

        slider = QSlider(Qt.Orientation.Vertical)
        slider.setRange(0, 100)
        slider.setMinimumHeight(200)

        layout.addWidget(color_box, 1)
        layout.addWidget(slider)