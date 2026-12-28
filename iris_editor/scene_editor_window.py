"""Окно для редактирования сцены"""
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

        self.resize(400, height // 2)
        self.move(0, 0)

        # Удалить текущий спрайт
        self.del_btn = QPushButton("Удалить текущий спрайт", parent=self)
        self.del_btn.resize(150, self.del_btn.height())
        self.del_btn.move(150, 0)

        # Добавить в сцену что-то
        button = QToolButton(parent=self)
        button.setText('Добавить в сцену...')
        button.resize(150, button.height())
        button.move(0, 0)
        button.show()

        menu = QMenu(button)
        self.enemy_action = menu.addAction("Враг")
        self.sprite_action = menu.addAction("Спрайт")
        self.sprite_on_forward_action = menu.addAction("Спрайт на переднем плане")
        self.sprite_on_back_action = menu.addAction("Спрайт на заднем плане")
        self.generator_action = menu.addAction("Генератор")
        self.level_exit_action = menu.addAction("Выход из уровня")
        self.wall_action = menu.addAction("Стена")

        button.setMenu(menu)
        button.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup)

        # Списки
        self.scene_buttons: list[QPushButton] = []

    def setup(self, scene: Scene):
        print(f'SceneEditorWindow;:setup;:')
        # Очищаем старые кнопки
        for button in self.scene_buttons:
            button.deleteLater()
        self.scene_buttons.clear()

        y = 1
        
        # Игрок
        player_button = QPushButton('Игрок', parent=self)
        player_button.clicked.connect(lambda checked=False, arg=scene.player: self.selected.emit(arg))
        player_button.resize(400, player_button.height())
        player_button.move(0, y * 30)
        self.scene_buttons.append(player_button)
        player_button.show()
        y += 1

        # Враги
        for enemy in scene.enemys:
            enemy_button = QPushButton(enemy.entity_name, parent=self)
            enemy_button.clicked.connect(lambda checked=False, arg=enemy: self.selected.emit(arg))
            enemy_button.resize(400, enemy_button.height())
            enemy_button.move(0, y * 30)
            self.scene_buttons.append(enemy_button)
            enemy_button.show()
            y += 1

        # Спрайты
        for sprite in scene.sprites:
            sprite_button = QPushButton(sprite.entity_name, parent=self)
            sprite_button.clicked.connect(lambda checked=False, arg=sprite: self.selected.emit(arg))
            sprite_button.resize(400, sprite_button.height())
            sprite_button.move(0, y * 30)
            self.scene_buttons.append(sprite_button)
            sprite_button.show()
            y += 1

        # Стены
        for wall in scene.walls:
            wall_button = QPushButton(wall.entity_name, parent=self)
            wall_button.clicked.connect(lambda checked=False, arg=wall: self.selected.emit(arg))
            wall_button.resize(400, wall_button.height())
            wall_button.move(0, y * 30)
            self.scene_buttons.append(wall_button)
            wall_button.show()
            y += 1


def main():
    app = QApplication(sys.argv)
    window = SceneEditor(app)
    scene = Scene()
    scene.from_json("assets/levels")
    scene.setup()
    scene.init()
    window.setup(scene)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()