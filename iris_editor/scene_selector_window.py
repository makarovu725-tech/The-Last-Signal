"""Окно для выбора уровней"""
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QFileDialog
from PyQt6.QtCore import pyqtSignal
import sys


class LevelSelector(QWidget):
    folder_selected = pyqtSignal(str)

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
        button.clicked.connect(self.select_folder)

        self.buttons: list[QPushButton] = []

    def setup(self, folder: list[str]):
        # Удаляем старые кнопки
        for btn in self.buttons:
            btn.deleteLater()
        self.buttons.clear()

        # Создаём новые
        y = 1
        for file in folder:
            button = QPushButton(file, parent=self)
            button.resize(400, button.height())
            button.move(0, y * 30)
            self.buttons.append(button)
            y += 1

    def select_folder(self):
        folder_path = QFileDialog.getExistingDirectory(
            self, "Выбрать папку", "."
        )
        if folder_path:
            self.setup(folder_path)
        print(f'LevelSelector:;select_folder;: "folder_path" = "{folder_path}";:')
        self.folder_selected.emit(folder_path)



def main():
    app = QApplication(sys.argv)
    window = LevelSelector(app)
    window.setup("assets/levels")
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()