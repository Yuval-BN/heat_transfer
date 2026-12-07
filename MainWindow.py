from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QSlider,
    QVBoxLayout,
    QWidget,
)

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Heat Transfer")
        self.setObjectName("mainWindow")

        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        self.color_box = QWidget()
        self.color_box.setObjectName("colorBox")
        self.color_box.setFixedSize(100, 200)

        self.temp_display = QLineEdit()
        self.temp_display.setObjectName("tempDisplay")
        self.temp_display.setReadOnly(True)
        self.temp_display.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.temp_display.setFixedWidth(50)

        self.temp_label = QLabel("Temp")
        self.temp_label.setObjectName("tempLabel")

        temp_row = QHBoxLayout()
        temp_row.setContentsMargins(5, 0, 0, 0)
        temp_row.addWidget(self.temp_display)
        temp_row.addWidget(self.temp_label)
        temp_row.addStretch()

        box_column = QVBoxLayout()
        box_column.setContentsMargins(0, 0, 0, 0)
        box_column.setSpacing(6)
        box_column.addWidget(self.color_box)
        box_column.addLayout(temp_row)

        self.slider = QSlider(Qt.Orientation.Vertical)
        self.slider.setObjectName("colorSlider")
        self.slider.setRange(0, 200)
        self.slider.setFixedHeight(200)

        layout.addLayout(box_column)
        layout.addWidget(self.slider)

        self.setStyleSheet("""
            QWidget#mainWindow {
                background-color: #eeeeee;
            }
            QWidget#colorBox {
                border: 1px solid #777777;
                border-radius: 4px;
            }
            QLineEdit#tempDisplay {
                background-color: #f8f8f8;
                color: #333333;
                border: 1px solid #b0b0b0;
                border-radius: 3px;
                padding: 3px;
            }
            QLabel#tempLabel {
                color: #333333;
                background-color: transparent;
            }
            QSlider#colorSlider::groove:vertical {
                width: 6px;
                background-color: #d0d0d0;
                border-radius: 3px;
            }
            QSlider#colorSlider::handle:vertical {
                height: 16px;
                margin: 0 -5px;
                background-color: #5b8def;
                border: 1px solid #3b6fc1;
                border-radius: 8px;
            }
            QSlider#colorSlider::add-page:vertical {
                background-color: #9bbcf5;
                border-radius: 3px;
            }
        """)
        self.slider.valueChanged.connect(self.update_color)
        self.update_color(0)

    def update_color(self, value):
        red = int(value * 255 / 200)
        self.color_box.setStyleSheet(f"background-color: rgb({red}, 0, 0);")
        self.temp_display.setText(f"{value} °C")
if __name__ == '__main__':
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()