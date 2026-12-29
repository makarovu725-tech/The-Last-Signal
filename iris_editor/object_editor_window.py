"""Окно для редактирования сцены"""
from PyQt6.QtWidgets import QApplication, QWidget, QLineEdit, QLabel, QFileDialog, QPushButton
from PyQt6.QtCore import pyqtSignal
from irclasses.scene import *
import arcade
import sys


class ObjectEditorWindow(QWidget):
    update_signal = pyqtSignal()

    def __init__(self, app):
        super().__init__()
        self.app = app
        self.setWindowTitle("Редактор Обектов")

        self.obj: arcade.Sprite = None

        # Получаем список экранов
        screens = app.screens()

        # Берём первый (обычно основной) экран
        screen = screens[0]
        height = screen.size().height()
        width = screen.size().width()

        self.resize(400, height)
        self.move(width - 400, 0)

        # Текстура
        self.texture_label = QLabel('Текстура', parent=self)
        self.texture_label.resize(400, self.texture_label.height())
        self.texture_label.move(0, 0 * 30)

        self.texture_entry = QLineEdit(parent=self)
        self.texture_entry.resize(320, self.texture_entry.height())
        self.texture_entry.editingFinished.connect(self.update_emit)
        self.texture_entry.move(0, 1 * 30)

        self.texture_button = QPushButton('Выбрать', parent=self)
        self.texture_button.resize(80, self.texture_button.height())
        self.texture_button.move(320, 1 * 30)
        self.texture_button.clicked.connect(self.select_texture)


        # Имя
        self.name_label = QLabel('Имя', parent=self)
        self.name_label.resize(400, self.name_label.height())
        self.name_label.move(0, 2 * 30)

        self.name_edit = QLineEdit(parent=self)
        self.name_edit.editingFinished.connect(self.update_emit)
        self.name_edit.resize(400, self.name_edit.height())
        self.name_edit.move(0, 3 * 30)

        # X
        self.pos_x_label = QLabel('Положение X', parent=self)
        self.pos_x_label.resize(400, self.pos_x_label.height())
        self.pos_x_label.move(0, 4 * 30)

        self.pos_x = QLineEdit(parent=self)
        self.pos_x.editingFinished.connect(self.update_emit)
        self.pos_x.resize(400, self.pos_x.height())
        self.pos_x.move(0, 5 * 30)

        # Y
        self.pos_y_label = QLabel('Положение Y', parent=self)
        self.pos_y_label.resize(400, self.pos_y_label.height())
        self.pos_y_label.move(0, 6 * 30)

        self.pos_y = QLineEdit(parent=self)
        self.pos_y.editingFinished.connect(self.update_emit)
        self.pos_y.resize(400, self.pos_y.height())
        self.pos_y.move(0, 7 * 30)

        # Размер X
        self.scale_x_label = QLabel('Размер X', parent=self)
        self.scale_x_label.resize(400, self.scale_x_label.height())
        self.scale_x_label.move(0, 8 * 30)

        self.scale_x = QLineEdit(parent=self)
        self.scale_x.editingFinished.connect(self.update_emit)
        self.scale_x.resize(400, self.scale_x.height())
        self.scale_x.move(0, 9 * 30)

        # Размер Y
        self.scale_y_label = QLabel('Размер Y', parent=self)
        self.scale_y_label.resize(400, self.scale_y_label.height())
        self.scale_y_label.move(0, 10 * 30)

        self.scale_y = QLineEdit(parent=self)
        self.scale_y.editingFinished.connect(self.update_emit)
        self.scale_y.resize(400, self.scale_y.height())
        self.scale_y.move(0, 11 * 30)

        # Индекс
        self.index_label = QLabel('Z индекс', parent=self)
        self.index_label.resize(400, self.index_label.height())
        self.index_label.move(0, 12 * 30)

        self.index_entry = QLineEdit(parent=self)
        self.index_entry.editingFinished.connect(self.update_emit)
        self.index_entry.resize(400, self.index_entry.height())
        self.index_entry.move(0, 13 * 30)

        self.hide_ui()

    def select_texture(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Выбрать изображение",
            'assets/images',
            "Изображения (*.png *.jpg *.jpeg *.bmp *.gif)"
        )
        if file_path:
            self.obj.texture = arcade.load_texture(file_path)
            self.texture_entry.setText(file_path)
        self.update_signal.emit()

    def update_emit(self, all=None):
        self.update_signal.emit()

    def setup(self, obj: arcade.Sprite):
        print("ObjectEditorWindow;:setup;:")
        self.obj = obj
        self.name_edit.setText(str(obj.entity_name))
        self.texture_entry.setText(str(obj.texture.file_path))
        self.pos_x.setText(str(obj.center_x))
        self.pos_y.setText(str(obj.center_y))
        self.scale_x.setText(str(obj.scale[0]))
        self.scale_y.setText(str(obj.scale[1]))
        self.index_entry.setText(str(obj.z_index))
        self.show_ui()

    def hide_ui(self):
        self.name_label.hide()
        self.name_edit.hide()
        self.pos_x_label.hide()
        self.pos_x.hide()
        self.pos_y_label.hide()
        self.pos_y.hide()
        self.scale_x_label.hide()
        self.scale_x.hide()
        self.scale_y_label.hide()
        self.scale_y.hide()
        self.texture_label.hide()
        self.texture_entry.hide()
        self.texture_button.hide()
        self.index_entry.hide()

    def show_ui(self):
        self.name_label.show()
        self.name_edit.show()
        self.pos_x_label.show()
        self.pos_x.show()
        self.pos_y_label.show()
        self.pos_y.show()
        self.scale_x_label.show()
        self.scale_x.show()
        self.scale_y_label.show()
        self.scale_y.show()
        self.texture_label.show()
        self.texture_entry.show()
        self.texture_button.show()
        self.index_entry.show()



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