"""Окно для выбора уровней"""
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QToolButton, QMenu
from PyQt6.QtCore import pyqtSignal
from irclasses.scene import *
import arcade
import sys


class SceneEditor(QWidget):
    selected = pyqtSignal(arcade.Sprite)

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
        button = QToolButton(parent=self)
        button.setText('Добавить в сцену...')
        button.resize(150, button.height())
        button.move(0, 0)
        button.show()

        menu = QMenu(button)
        menu.addMenu("Враг")
        menu.addMenu("Спрайт")
        menu.show()

        button.setMenu(menu)

        # Списки
        self.scene_buttons: list[QPushButton] = []

    def setup(self, scene: Scene):
        # Очищаем старые кнопки
        for button in self.scene_buttons:
            button.deleteLater()
            self.scene_buttons.clear()

        y = 1
        
        # Игрок
        player_button = QPushButton('Игрок', parent=self)
        player_button.clicked.connect(lambda checked=False, arg=scene.player: self.selected.emit(arg))
        player_button.move(0, y * 30)
        self.scene_buttons.append(player_button)
        player_button.show()
        y += 1

        # Враги
        for enemy in scene.enemys:
            enemy_button = QPushButton(enemy.entity_name, parent=self)
            enemy_button.clicked.connect(lambda checked=False, arg=enemy: self.selected.emit(arg))
            enemy_button.move(0, y * 30)
            self.scene_buttons.append(enemy_button)
            enemy_button.show()
            y += 1

        # Спрайты
        for sprite in scene.sprites:
            sprite_button = QPushButton(str(y), parent=self)
            sprite_button.clicked.connect(lambda checked=False, arg=sprite: self.selected.emit(arg))
            sprite_button.move(0, y * 30)
            self.scene_buttons.append(sprite_button)
            sprite_button.show()
            y += 1


def main():
    app = QApplication(sys.argv)
    window = SceneEditor(app)
    window.setup("assets/levels")
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()