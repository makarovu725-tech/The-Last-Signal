"""Окно для выбора уровней"""
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton
from PyQt6.QtCore import QSize
from irclasses.scene import *
import sys


class SceneEditor(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.setWindowTitle("Редактор сцены")

        # Получаем список экранов
        screens = app.screens()

        # Берём первый (обычно основной) экран
        screen = screens[0]
        height = screen.size().height()
        width = screen.size().width()

        self.resize(400, height)
        self.move(width - 400, 0)

        # Добавить в сцену что-то

        # Списки
        self.scene_buttons: list[QPushButton] = []

    def setup(self, scene: Scene):
        # Очищаем старые кнопки
        for button in self.scene_buttons:
            button.deleteLater()
            self.scene_buttons.clear()
        
        # Игрок
        player_button = QPushButton('Игрок', parent=self)
        player_button.move(0, 0)
        self.scene_buttons.append(player_button)

        # Враги
        y = 2
        for enemy in scene.enemys:
            enemy_button = QPushButton(enemy.entity_name, parent=self)
            enemy_button.move(0, y * 30)
            self.scene_buttons.append(enemy_button)
            y += 1

        # Спрайты
        for sprite in scene.sprites:
            sprite_button = QPushButton(str(y), parent=self)
            sprite_button.move(0, y * 30)
            self.scene_buttons.append(sprite_button)
            y += 1



def main():
    app = QApplication(sys.argv)
    window = SceneEditor(app)
    window.setup("assets/levels")
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()