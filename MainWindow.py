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

        color_box = QWidget()
        color_box.setObjectName("colorBox")
        color_box.setFixedSize(100, 300)

        slider = QSlider(Qt.Orientation.Vertical)
        slider.setObjectName("colorSlider")
        slider.setRange(0, 100)
        slider.setFixedHeight(100)

        layout.addWidget(color_box)
        layout.addWidget(slider)

        self.setStyleSheet("""
            QWidget#mainWindow {
                background-color: #eeeeee;
            }
            QWidget#colorBox {
                background-color: rgb(255, 0, 0);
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


if __name__ == '__main__':
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()