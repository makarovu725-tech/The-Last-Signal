"""Окно для выбора уровней"""
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton
from PyQt6.QtCore import QSize
import sys
import os


class LevelSelector(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.setWindowTitle("Выбор уровней")
        self.resize(400, 700)

        button = QPushButton("Выбрать папку с уровнями", parent=self)
        button.move(0, 0)

    def setup(self, folder: str):
        pass



def main():
    app = QApplication(sys.argv)
    window = LevelSelector(app)
    window.setup("assets/levels")
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()