from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QAbstractSpinBox,
    QDoubleSpinBox,
    QGridLayout,
    QLabel,
    QLineEdit,
    QSlider,
    QWidget,
)

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Heat Transfer")
        self.setObjectName("mainWindow")

        layout = QGridLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setHorizontalSpacing(12)
        layout.setVerticalSpacing(12)

        self.color_box = QWidget()
        self.color_box.setObjectName("colorBox")
        self.color_box.setFixedSize(100, 200)

        self.color_box_2 = QWidget()
        self.color_box_2.setObjectName("colorBox2")
        self.color_box_2.setFixedSize(100, 200)

        self.temp_display = QLineEdit()
        self.temp_display.setObjectName("tempDisplay")
        self.temp_display.setReadOnly(True)
        self.temp_display.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.temp_display.setFixedSize(65, 26)

        self.temp_label = QLabel("Temp")
        self.temp_label.setObjectName("tempLabel")

        self.mass_input = QDoubleSpinBox()
        self.mass_input.setObjectName("massInput")
        self.mass_input.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        self.mass_input.setRange(0.01, 10000.0)
        self.mass_input.setFixedSize(65, 26)
        self.mass_label = QLabel("Mass")
        self.mass_label.setObjectName("massLabel")

        self.heat_capacity_input = QDoubleSpinBox()
        self.heat_capacity_input.setObjectName("heatCapacityInput")
        self.heat_capacity_input.setButtonSymbols(
            QAbstractSpinBox.ButtonSymbols.NoButtons
        )
        self.heat_capacity_input.setRange(0.01, 10000.0)
        self.heat_capacity_input.setFixedSize(65, 26)
        self.heat_capacity_label = QLabel("Heat Cap.")
        self.heat_capacity_label.setObjectName("heatCapacityLabel")

        right_fields = QGridLayout()
        right_fields.setContentsMargins(0, 0, 0, 0)
        right_fields.setHorizontalSpacing(6)
        right_fields.setVerticalSpacing(6)
        right_fields.addWidget(self.temp_display, 0, 0)
        right_fields.addWidget(self.temp_label, 0, 1)
        right_fields.addWidget(self.mass_input, 1, 0)
        right_fields.addWidget(self.mass_label, 1, 1)
        right_fields.addWidget(self.heat_capacity_input, 2, 0)
        right_fields.addWidget(self.heat_capacity_label, 2, 1)

        self.temp_display_2 = QLineEdit()
        self.temp_display_2.setObjectName("tempDisplay2")
        self.temp_display_2.setReadOnly(True)
        self.temp_display_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.temp_display_2.setFixedSize(65, 26)

        self.temp_label_2 = QLabel("Temp")
        self.temp_label_2.setObjectName("tempLabel2")

        self.mass_input_2 = QDoubleSpinBox()
        self.mass_input_2.setObjectName("massInput2")
        self.mass_input_2.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        self.mass_input_2.setRange(0.01, 10000.0)
        self.mass_input_2.setFixedSize(65, 26)
        self.mass_label_2 = QLabel("Mass")
        self.mass_label_2.setObjectName("massLabel2")

        self.heat_capacity_input_2 = QDoubleSpinBox()
        self.heat_capacity_input_2.setObjectName("heatCapacityInput2")
        self.heat_capacity_input_2.setButtonSymbols(
            QAbstractSpinBox.ButtonSymbols.NoButtons
        )
        self.heat_capacity_input_2.setRange(0.01, 10000.0)
        self.heat_capacity_input_2.setFixedSize(65, 26)
        self.heat_capacity_label_2 = QLabel("Heat Cap.")
        self.heat_capacity_label_2.setObjectName("heatCapacityLabel2")

        left_fields = QGridLayout()
        left_fields.setContentsMargins(0, 0, 0, 0)
        left_fields.setHorizontalSpacing(6)
        left_fields.setVerticalSpacing(6)
        left_fields.addWidget(self.temp_label_2, 0, 0)
        left_fields.addWidget(self.temp_display_2, 0, 1)
        left_fields.addWidget(self.mass_label_2, 1, 0)
        left_fields.addWidget(self.mass_input_2, 1, 1)
        left_fields.addWidget(self.heat_capacity_label_2, 2, 0)
        left_fields.addWidget(self.heat_capacity_input_2, 2, 1)

        self.conductor = QWidget()
        self.conductor.setObjectName("conductor")
        self.conductor.setFixedSize(120, 16)

        self.slider_2 = QSlider(Qt.Orientation.Vertical)
        self.slider_2.setObjectName("colorSlider2")
        self.slider_2.setRange(0, 200)
        self.slider_2.setFixedHeight(200)

        self.slider = QSlider(Qt.Orientation.Vertical)
        self.slider.setObjectName("colorSlider")
        self.slider.setRange(0, 200)
        self.slider.setFixedHeight(200)

        layout.addWidget(self.slider_2, 0, 0, Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(
            self.color_box_2, 0, 1, Qt.AlignmentFlag.AlignHCenter
        )
        layout.addLayout(left_fields, 1, 1)
        layout.addWidget(
            self.conductor,
            0,
            2,
            Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter,
        )
        layout.addWidget(self.color_box, 0, 3, Qt.AlignmentFlag.AlignHCenter)
        layout.addLayout(right_fields, 1, 3)
        layout.addWidget(self.slider, 0, 4, Qt.AlignmentFlag.AlignVCenter)

        self.setStyleSheet("""
            QWidget#mainWindow {
                background-color: #eeeeee;
            }
            QWidget#colorBox, QWidget#colorBox2 {
                border: 1px solid #777777;
                border-radius: 4px;
            }
            QWidget#colorBox2 {
                background-color: rgb(0, 0, 0);
            }
            QWidget#conductor {
                background-color: #888888;
            }
            QLineEdit#tempDisplay, QLineEdit#tempDisplay2 {
                background-color: #f8f8f8;
                color: #000000;
                border: 1px solid #b0b0b0;
                border-radius: 3px;
                padding: 3px;
            }
            QLabel#tempLabel, QLabel#massLabel, QLabel#heatCapacityLabel,
            QLabel#tempLabel2, QLabel#massLabel2, QLabel#heatCapacityLabel2 {
                color: #000000;
                background-color: transparent;
            }
            QDoubleSpinBox#massInput, QDoubleSpinBox#heatCapacityInput,
            QDoubleSpinBox#massInput2, QDoubleSpinBox#heatCapacityInput2 {
                background-color: #f8f8f8;
                color: #000000;
                border: 1px solid #b0b0b0;
                border-radius: 3px;
                padding: 3px;
            }
            QSlider#colorSlider::groove:vertical,
            QSlider#colorSlider2::groove:vertical {
                width: 6px;
                background-color: #d0d0d0;
                border-radius: 3px;
            }
            QSlider#colorSlider::handle:vertical,
            QSlider#colorSlider2::handle:vertical {
                height: 16px;
                margin: 0 -5px;
                background-color: #5b8def;
                border: 1px solid #3b6fc1;
                border-radius: 8px;
            }
            QSlider#colorSlider::add-page:vertical,
            QSlider#colorSlider2::add-page:vertical {
                background-color: #9bbcf5;
                border-radius: 3px;
            }
        """)
        self.slider.valueChanged.connect(self.update_color)
        self.update_color(0)

        self.slider_2.valueChanged.connect(self.update_color_2)
        self.update_color_2(0)

    def update_color(self, value):
        red = int(value * 255 / 200)
        self.color_box.setStyleSheet(f"background-color: rgb({red}, 0, 0);")
        self.temp_display.setText(f"{value} °C")

    def update_color_2(self, value):
        red = int(value * 255 / 200)
        self.color_box_2.setStyleSheet(f"background-color: rgb({red}, 0, 0);")
        self.temp_display_2.setText(f"{value} °C")



if __name__ == '__main__':
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()