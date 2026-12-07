from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QPushButton, QLineEdit, QLabel, QComboBox, QMessageBox)
from body import Body

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()