"""Окно для редактирования сцены"""
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLineEdit, QComboBox, QLabel
from PyQt6.QtCore import pyqtSignal
from irclasses.scene import *
import arcade
import sys


class ObjectEditorWindow(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.setWindowTitle("Редактор Обектов")

        # Получаем список экранов
        screens = app.screens()

        # Берём первый (обычно основной) экран
        screen = screens[0]
        height = screen.size().height()
        width = screen.size().width()

        self.resize(400, height)
        self.move(width - 400, 0)

        # Текстура
        self.texture_entry = QLineEdit(parent=self)
        self.texture_entry.resize(400, self.texture_entry.height())
        self.texture_entry.move(0, 0)

        # Имя
        self.name = QLineEdit(parent=self)
        self.name.resize(400, self.name.height())
        self.name.move(0, 30)

        # X
        self.pos_x = QLineEdit(parent=self)
        self.pos_x.resize(400, self.pos_x.height())
        self.pos_x.move(0, 2 * 30)

        # Y
        self.pos_y = QLineEdit(parent=self)
        self.pos_y.resize(400, self.pos_y.height())
        self.pos_y.move(0, 3 * 30)

        # Размер
        self.scale = QLineEdit(parent=self)
        self.scale.resize(400, self.scale.height())
        self.scale.move(0, 4 * 30)

        # Центр
        self.center = QComboBox(parent=self)
        self.center.resize(400, self.center.height())
        self.center.addItem("False", False)
        self.center.addItem("True", True)
        self.center.move(0, 5 * 30)

    def setup(self, obj: arcade.Sprite):
        if isinstance(obj, Entity):
            self.name.setText(obj.entity_name)
        self.pos_x.setText(str(obj.center_x))
        self.pos_y.setText(str(obj.center_y))
        self.scale.setText(str(obj.scale))



def main():
    app = QApplication(sys.argv)
    window = ObjectEditorWindow(app)
    scene = Scene()
    scene.from_json("assets/levels")
    scene.setup()
    scene.init()
    window.setup(scene)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()