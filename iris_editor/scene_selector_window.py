"""Окно для выбора уровней"""
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton
import sys


class LevelSelector(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.setWindowTitle("Проводник")

        # Получаем список экранов
        screens = app.screens()

        # Берём первый (обычно основной) экран
        screen = screens[0]
        height = screen.size().height()

        self.resize(400, height // 2)
        self.move(0, height // 2)

        button = QPushButton("Выбрать папку с уровнями", parent=self)
        button.move(0, 0)

        self.buttons: list[QPushButton] = []

    def setup(self, folder: list[str]):
        y = 1
        for file in folder:
            button = QPushButton(file, parent=self)
            button.move(0, y * 30)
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