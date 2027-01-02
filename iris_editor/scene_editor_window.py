"""Окно для редактирования сцены"""
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QToolButton, QMenu, QScrollArea, QVBoxLayout
from PyQt6.QtCore import pyqtSignal, Qt
from irclasses.scene import *
import arcade
import sys


class SceneEditor(QWidget):
    selected = pyqtSignal(object)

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

        self.scroll_area = QScrollArea(parent=self)
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.resize(400, self.height() - 30)
        self.scroll_area.move(0, 30)

        self.content = QWidget()
        self.layout = QVBoxLayout(self.content)

        self.layout.setSpacing(2)
        self.layout.setContentsMargins(0, 0, 0, 0)
        self.layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.scroll_area.setWidget(self.content)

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
        print('SceneEditorWindow;:setup;:')

        # Очищаем старые кнопки
        for button in self.scene_buttons:
            button.deleteLater()
        self.scene_buttons.clear()

        # Игрок
        player_button = QPushButton('Игрок')
        player_button.clicked.connect(
            lambda checked=False, arg=scene.player: self.selected.emit(arg)
        )
        player_button.setMinimumSize(400, 30)
        self.layout.addWidget(player_button)
        self.scene_buttons.append(player_button)

        # Остальные объекты
        for objects in (
            scene.enemys,
            scene.sprites,
            scene.walls,
            scene.lights,
            scene.spot_lights
        ):
            for obj in objects:
                button = QPushButton(obj.entity_name)
                button.setMinimumSize(400, 30)
                button.clicked.connect(
                    lambda checked=False, arg=obj: self.selected.emit(arg)
                )

                self.layout.addWidget(button)
                self.scene_buttons.append(button)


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