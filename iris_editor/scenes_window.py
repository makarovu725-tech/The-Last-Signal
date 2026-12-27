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

        self.buttons: list[QPushButton] = []

    def setup(self, folder: list[str]):
        y = 1
        for file in folder:
            button = QPushButton(file, parent=self)
            button.move(0, y * 30)
            button.id = file
            self.buttons.append(button)
            y += 1



def main():
    app = QApplication(sys.argv)
    window = LevelSelector(app)
    window.setup("assets/levels")
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()