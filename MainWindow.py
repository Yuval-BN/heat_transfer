from body import Body
from About import AboutWindow
from GraphWindow import GraphWindow
from pathlib import Path
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QApplication,
    QAbstractSpinBox,
    QDoubleSpinBox,
    QGridLayout,
    QComboBox,
    QLabel,
    QLineEdit,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
    QMessageBox,
)

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.body1 = None
        self.body2 = None
        self.dt = 0.01
        self.counter = 0
        self.time_list = []
        self.body1_temperatures = []
        self.body2_temperatures = []

        self.graph_window = GraphWindow(self)
        self.about_window = AboutWindow()


        self.setWindowTitle("Heat Transfer")
        self.setObjectName("mainWindow")

        layout = QGridLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setHorizontalSpacing(0)
        layout.setVerticalSpacing(12)
        layout.setColumnMinimumWidth(1, 12)
        layout.setColumnMinimumWidth(5, 12)

        self.color_box = QWidget()
        self.color_box.setObjectName("colorBox")
        self.color_box.setFixedSize(100, 200)

        self.color_box_2 = QWidget()
        self.color_box_2.setObjectName("colorBox2")
        self.color_box_2.setFixedSize(100, 200)

        self.conductivity_input = QDoubleSpinBox()
        self.conductivity_input.setObjectName("conductivityInput")
        self.conductivity_input.setButtonSymbols(
            QAbstractSpinBox.ButtonSymbols.NoButtons
        )
        self.conductivity_input.setRange(0.01, 10000.0)
        self.conductivity_input.setSuffix(" J/s°C")
        self.conductivity_input.setFixedSize(95, 26)
        self.conductivity_label = QLabel("Conductivity")
        self.conductivity_label.setObjectName("conductivityLabel")

        conductivity_column = QVBoxLayout()
        conductivity_column.setContentsMargins(0, 0, 0, 0)
        conductivity_column.setSpacing(4)
        conductivity_column.addWidget(
            self.conductivity_label, alignment=Qt.AlignmentFlag.AlignHCenter
        )
        conductivity_column.addWidget(
            self.conductivity_input, alignment=Qt.AlignmentFlag.AlignHCenter
        )

        self.temp_display = QLineEdit()
        self.temp_display.setObjectName("tempDisplay")
        self.temp_display.setReadOnly(True)
        self.temp_display.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.temp_display.setFixedSize(95, 26)

        self.temp_label = QLabel("Temp")
        self.temp_label.setObjectName("tempLabel")

        self.mass_input = QDoubleSpinBox()
        self.mass_input.setObjectName("massInput")
        self.mass_input.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        self.mass_input.setRange(0.01, 10000.0)
        self.mass_input.setSuffix(" kg")
        self.mass_input.setFixedSize(95, 26)
        self.mass_label = QLabel("Mass")
        self.mass_label.setObjectName("massLabel")

        self.heat_capacity_input = QDoubleSpinBox()
        self.heat_capacity_input.setObjectName("heatCapacityInput")
        self.heat_capacity_input.setButtonSymbols(
            QAbstractSpinBox.ButtonSymbols.NoButtons
        )
        self.heat_capacity_input.setRange(0.01, 10000.0)
        self.heat_capacity_input.setSuffix(" J/kg°C")
        self.heat_capacity_input.setFixedSize(95, 26)
        self.heat_capacity_label = QLabel("Heat Cap.")
        self.heat_capacity_label.setObjectName("heatCapacityLabel")

        self.materials = {
            "Custom": None,
            "Copper": 385.0,
            "Iron": 450.0,
            "Aluminum": 900.0,
            "Water": 4184.0,
            }
        
        self.material_selector = QComboBox()
        self.material_selector.setObjectName("materialSelector")
        self.material_selector.addItems(self.materials.keys())
        self.material_selector.setFixedSize(95, 26)
        self.material_label = QLabel("Material")
        self.material_label.setObjectName("materialLabel")
        
        self.material_selector_2 = QComboBox()
        self.material_selector_2.setObjectName("materialSelector2")
        self.material_selector_2.addItems(self.materials.keys())
        self.material_selector_2.setFixedSize(95, 26)
        self.material_label_2 = QLabel("Material")
        self.material_label_2.setObjectName("materialLabel2")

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
        right_fields.addWidget(self.material_selector, 3, 0)
        right_fields.addWidget(self.material_label, 3, 1)

        self.temp_display_2 = QLineEdit()
        self.temp_display_2.setObjectName("tempDisplay2")
        self.temp_display_2.setReadOnly(True)
        self.temp_display_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.temp_display_2.setFixedSize(95, 26)

        self.temp_label_2 = QLabel("Temp")
        self.temp_label_2.setObjectName("tempLabel2")

        self.mass_input_2 = QDoubleSpinBox()
        self.mass_input_2.setObjectName("massInput2")
        self.mass_input_2.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        self.mass_input_2.setRange(0.01, 10000.0)
        self.mass_input_2.setSuffix(" kg")
        self.mass_input_2.setFixedSize(95, 26)
        self.mass_label_2 = QLabel("Mass")
        self.mass_label_2.setObjectName("massLabel2")

        self.heat_capacity_input_2 = QDoubleSpinBox()
        self.heat_capacity_input_2.setObjectName("heatCapacityInput2")
        self.heat_capacity_input_2.setButtonSymbols(
            QAbstractSpinBox.ButtonSymbols.NoButtons
        )
        self.heat_capacity_input_2.setRange(0.01, 10000.0)
        self.heat_capacity_input_2.setSuffix(" J/kg°C")
        self.heat_capacity_input_2.setFixedSize(95, 26)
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
        left_fields.addWidget(self.material_label_2, 3, 0)
        left_fields.addWidget(self.material_selector_2, 3, 1)

        self.conductor = QWidget()
        self.conductor.setObjectName("conductor")
        self.conductor.setFixedSize(120, 16)

        self.start_stop_button = QPushButton("Start")
        self.start_stop_button.setObjectName("startStopButton")
        self.start_stop_button.setCheckable(True)
        self.start_stop_button.setFixedSize(80, 30)

        self.open_graph_button = QPushButton("Graph")
        self.open_graph_button.setObjectName("openGraphButton")
        self.open_graph_button.setFixedSize(80, 30)

        self.about_button = QPushButton("About")
        self.about_button.setObjectName("aboutButton")
        self.about_button.setFixedSize(80, 30)
        self.reset_button = QPushButton("Reset")
        self.reset_button.setObjectName("resetButton")
        self.reset_button.setFixedSize(80, 30)

        self.slider_2 = QSlider(Qt.Orientation.Vertical)
        self.slider_2.setObjectName("colorSlider2")
        self.slider_2.setRange(0, 200)
        self.slider_2.setFixedHeight(200)

        self.slider = QSlider(Qt.Orientation.Vertical)
        self.slider.setObjectName("colorSlider")
        self.slider.setRange(0, 200)
        self.slider.setFixedHeight(200)

        center_column = QVBoxLayout()
        center_column.setContentsMargins(0, 0, 0, 0)
        center_column.setSpacing(0)
        center_column.addSpacing(34)
        center_column.addLayout(conductivity_column)
        center_column.addSpacing(12)
        center_column.addWidget(self.conductor, alignment=Qt.AlignmentFlag.AlignHCenter)
        center_column.addSpacing(16)
        center_column.addWidget(
            self.start_stop_button, alignment=Qt.AlignmentFlag.AlignHCenter
        )
        center_column.addSpacing(12)
        center_column.addWidget(
            self.open_graph_button, alignment=Qt.AlignmentFlag.AlignHCenter
        )
        center_column.addSpacing(12)
        center_column.addWidget(
            self.about_button, alignment=Qt.AlignmentFlag.AlignHCenter
        )
        center_column.addSpacing(12)
        center_column.addWidget(
            self.reset_button, alignment=Qt.AlignmentFlag.AlignHCenter
        )
        center_column.addStretch()

        layout.addWidget(self.slider_2, 0, 0, Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(self.color_box_2, 0, 2, Qt.AlignmentFlag.AlignRight)
        layout.addLayout(left_fields, 1, 2)
        layout.addLayout(center_column, 0, 3)
        layout.addWidget(self.color_box, 0, 4, Qt.AlignmentFlag.AlignLeft)
        layout.addLayout(right_fields, 1, 4)
        layout.addWidget(self.slider, 0, 6, Qt.AlignmentFlag.AlignVCenter)

        self.mass_input.setValue(10.0)
        self.mass_input_2.setValue(10.0)
        self.heat_capacity_input.setValue(0.4)
        self.heat_capacity_input_2.setValue(0.4)
        self.conductivity_input.setValue(1.0)
        
        stylesheet_path = Path(__file__).with_name("style.qss")
        self.setStyleSheet(stylesheet_path.read_text(encoding="utf-8"))
        self.slider.valueChanged.connect(self.update_color)
        self.update_color(0)

        self.slider_2.valueChanged.connect(self.update_color_2)
        self.update_color_2(0)

        self.start_stop_button.toggled.connect(self.on_start_stop_toggled)
        self.open_graph_button.clicked.connect(self.open_graph_window)
        self.about_button.clicked.connect(self.open_about_window)

        self.material_selector_2.currentTextChanged.connect(self.on_material_2_changed)
        self.material_selector.currentTextChanged.connect(self.on_material_changed)
        self.heat_capacity_input_2.editingFinished.connect(self.set_material_2_custom)
        self.heat_capacity_input.editingFinished.connect(self.set_material_custom)
        self.reset_button.clicked.connect(self.reset_simulation)

        self.timer = QTimer(self)
        self.timer.setInterval(10)
        self.timer.timeout.connect(self.on_timer)

    def open_graph_window(self):
        self.graph_window.show()

    def open_about_window(self):
        self.about_window.show()
        self.about_window.raise_()

    def on_start_stop_toggled(self, checked: bool) -> None:
        if checked:
            self.start_stop_button.setText("Stop")
            self.body1 = Body(
                self.mass_input_2.value(),
                self.heat_capacity_input_2.value(),
                float(self.slider_2.value()),
            )
            self.body2 = Body(
                self.mass_input.value(),
                self.heat_capacity_input.value(),
                float(self.slider.value()),
            )

            self.counter = 0
            self.time_list = []
            self.body1_temperatures = []
            self.body2_temperatures = []
            self.timer.start()

        else:
            self.start_stop_button.setText("Start")
            self.timer.stop()

    def update_color(self, value):
        red = int(value * 255 / 200)
        self.color_box.setStyleSheet(f"background-color: rgb({red}, 0, 0);")
        self.temp_display.setText(f"{value} °C")

    def update_color_2(self, value):
        red = int(value * 255 / 200)
        self.color_box_2.setStyleSheet(f"background-color: rgb({red}, 0, 0);")
        self.temp_display_2.setText(f"{value} °C")

    def on_timer(self):
        self.time_list.append(self.counter * self.dt)
        self.body1_temperatures.append(self.body1.temperature)
        self.body2_temperatures.append(self.body2.temperature)
        self.counter += 1
        k = self.conductivity_input.value()
        I1 = k * (self.body2.temperature - self.body1.temperature)
        I2 = k * (self.body1.temperature - self.body2.temperature)

        Q1 = I1 * self.dt
        Q2 = I2 * self.dt

        T1 = self.body1.add_heat(Q1)
        T2 = self.body2.add_heat(Q2)

        self.slider_2.setValue(round(T1))
        self.temp_display_2.setText(f"{T1:.2f} °C")

        self.slider.setValue(round(T2))
        self.temp_display.setText(f"{T2:.2f} °C")

        if abs(T1 - T2) < 0.01:
            self.start_stop_button.setChecked(False)
            QMessageBox.information(
                self,
                "Thermal Equilibrium",
                f"The system reached thermal equilibrium at {T1:.2f} °C.",
            )

    def on_material_changed(self, material_name: str) -> None:
        cp = self.materials.get(material_name)
        if cp is not None:
            self.heat_capacity_input.setValue(cp)

    def on_material_2_changed(self, material_name: str) -> None:
        cp = self.materials.get(material_name)
        if cp is not None:
            self.heat_capacity_input_2.setValue(cp)

    def set_material_custom(self) -> None:
        self.material_selector.setCurrentText("Custom")

    def set_material_2_custom(self) -> None:
        self.material_selector_2.setCurrentText("Custom")

    def reset_simulation(self) -> None:
        self.start_stop_button.setChecked(False)

        self.slider_2.setValue(0)
        self.slider.setValue(0)

        self.mass_input_2.setValue(10.0)
        self.mass_input.setValue(10.0)
        self.material_selector_2.setCurrentText("Custom")
        self.material_selector.setCurrentText("Custom")
        self.heat_capacity_input_2.setValue(0.4)
        self.heat_capacity_input.setValue(0.4)
        self.conductivity_input.setValue(1.0)

        self.body1 = None
        self.body2 = None
        self.counter = 0
        self.time_list = []
        self.body1_temperatures = []
        self.body2_temperatures = []
        self.graph_window.clear_all()

if __name__ == '__main__':
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()