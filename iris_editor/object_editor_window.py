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

        self.buttons: list[QLineEdit | QLabel] = []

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
        self.obj: IrisObject = obj

        for wd in self.buttons:
            wd.deleteLater()
        self.buttons.clear()

        y = 1
        for field_name in self.obj.editor_fields.keys():
            label = QLabel(field_name, parent=self)
            label.resize(400, label.height())
            label.move(0, y * 30)
            label.show()
            self.buttons.append(label)
            y += 1

            line = QLineEdit(parent=self)
            line.resize(400, line.height())
            line.move(0, y * 30)
            line.setText(str(getattr(obj, field_name)))
            line.editingFinished.connect(lambda arg=line, name=field_name: self.obj.editor_fields[name](arg.text()))
            line.show()
            self.buttons.append(line)

            if field_name in obj.editor_tags and obj.editor_tags[field_name] == 'texture':
                line.setText(str(getattr(obj, field_name).file_path))
                line.resize(400 - 100, line.height())
                texture_btn = QPushButton('Выбрать', parent=self)
                texture_btn.resize(100, texture_btn.height())
                texture_btn.move(400 - 100, y * 30)
                texture_btn.clicked.connect(self.select_texture)
                texture_btn.show()
                self.buttons.append(texture_btn)

            y += 1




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