from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QHBoxLayout, QSlider, QWidget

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

        self.slider = QSlider(Qt.Orientation.Vertical)
        self.slider.setObjectName("colorSlider")
        self.slider.setRange(0, 100)
        self.slider.setFixedHeight(200)

        layout.addWidget(self.color_box)
        layout.addWidget(self.slider)

        self.setStyleSheet("""
            QWidget#mainWindow {
                background-color: #eeeeee;
            }
            QWidget#colorBox {
                border: 1px solid #777777;
                border-radius: 4px;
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
        red = int(value * 255 / 100)
        self.color_box.setStyleSheet(f"background-color: rgb({red}, 0, 0);")

if __name__ == '__main__':
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()