from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QTimer

from engine import drawing as Drawing
from irclasses.scene import *

from iris_editor.scene_selector_window import *
from iris_editor import scene_selector as SceneSelector

from iris_editor.scene_editor_window import *
from iris_editor import scene_editor as SceneEditorModule

from iris_editor import object_editor as ObjectEditor
from iris_editor.object_editor_window import *

from iris_editor import editor_logic as EditorLogic

from libs.signal import *
from libs.classes_converter import *

from engine import engine as Engine

import arcade
import sys

APP = None
LEVEL_WINDOW = None
SCENE_EDITOR = None
OBJECT_EDITOR = None
TIMER = QTimer()

scene: Scene = None
project = Engine.get_project()


def init() -> None:
    print('Editor;:init;:')
    global APP
    global LEVEL_WINDOW
    global SCENE_EDITOR
    global OBJECT_EDITOR

    APP = QApplication(sys.argv)

    SceneSelector.init(project)

    LEVEL_WINDOW = LevelSelector(APP)
    LEVEL_WINDOW.setup(SceneSelector.get_scenes())
    LEVEL_WINDOW.folder_selected.connect(SceneSelector.set_folder)
    LEVEL_WINDOW.folder_selected.connect(lambda: LEVEL_WINDOW.setup(SceneSelector.get_scenes()))

    SCENE_EDITOR = SceneEditor(APP)
    SCENE_EDITOR.enemy_action.triggered.connect(SceneEditorModule.add_enemy_to_scene)
    SCENE_EDITOR.sprite_action.triggered.connect(SceneEditorModule.add_sprite_to_scene)
    SCENE_EDITOR.wall_action.triggered.connect(SceneEditorModule.add_wall_to_scene)
    SceneEditorModule.update.connect(SCENE_EDITOR.setup)

    OBJECT_EDITOR = ObjectEditorWindow(APP)
    OBJECT_EDITOR.update_signal.connect(lambda: SCENE_EDITOR.setup(scene))

    SCENE_EDITOR.del_btn.clicked.connect(lambda: SceneEditorModule.delete_sprite(OBJECT_EDITOR.obj))

    OBJECT_EDITOR.name_edit.editingFinished.connect(lambda checked=False: ObjectEditor.set_name(OBJECT_EDITOR.name_edit.text()))
    OBJECT_EDITOR.texture_entry.editingFinished.connect(lambda checked=False: ObjectEditor.change_texture(OBJECT_EDITOR.texture_entry.text()))
    OBJECT_EDITOR.pos_x.editingFinished.connect(lambda checked=False: ObjectEditor.change_x(str_to_float(OBJECT_EDITOR.pos_x.text())))
    OBJECT_EDITOR.pos_y.editingFinished.connect(lambda checked=False: ObjectEditor.change_y(str_to_float(OBJECT_EDITOR.pos_y.text())))
    OBJECT_EDITOR.scale_x.editingFinished.connect(lambda checked=False: ObjectEditor.change_scale_x(str_to_float(OBJECT_EDITOR.scale_x.text())))
    OBJECT_EDITOR.scale_y.editingFinished.connect(lambda checked=False: ObjectEditor.change_scale_y(str_to_float(OBJECT_EDITOR.scale_y.text())))
    OBJECT_EDITOR.index_entry.editingFinished.connect(lambda checked=False: ObjectEditor.change_index(str_to_int(OBJECT_EDITOR.index_entry.text())))

    SCENE_EDITOR.selected.connect(OBJECT_EDITOR.setup)
    SCENE_EDITOR.selected.connect(ObjectEditor.set_obj)

    EditorLogic.save_signal.connect(lambda: SceneSelector.save_scene(scene))
    EditorLogic.delete_signal.connect(lambda: SceneEditorModule.delete_sprite(OBJECT_EDITOR.obj))
    EditorLogic.copy_signal.connect(lambda: SceneEditorModule.copy_sprite(OBJECT_EDITOR.obj))

    for btn in LEVEL_WINDOW.buttons:
        btn.clicked.connect(lambda checked=False, arg=btn.text(): set_scene(SceneSelector.get_scene(arg)))

    Drawing.init(EditorLogic.update, EditorLogic.on_key_press, EditorLogic.on_key_release, EditorLogic.on_mouse_press,
                 EditorLogic.on_mouse_drag, EditorLogic.on_mouse_release, project['screen_width'], project['screen_height'],
                 project['name'], True, False, project['vsync'])
    Drawing.closed.connect(APP.quit)
    Drawing.WINDOW.future_lighting = False


def update():
    global scene
    global OBJECT_EDITOR
    if EditorLogic.dragging_sprite:
        OBJECT_EDITOR.setup(EditorLogic.dragging_sprite)
        ObjectEditor.set_obj(EditorLogic.dragging_sprite)


def init_editor_ui(all) -> None:
    global APP
    global LEVEL_WINDOW
    global OBJECT_EDITOR

    LEVEL_WINDOW.show()
    SCENE_EDITOR.show()
    OBJECT_EDITOR.show()
    change_scene_to_file(Engine.get_project()['main_scene'])
    sys.exit(APP.exec())
    print("Редактор окончил свою работу")


def start() -> None:
    print(f'Editor;:start;:')
    arcade.schedule_once(init_editor_ui, 0.1)

    TIMER.setInterval(10)
    TIMER.timeout.connect(Drawing.update)
    TIMER.timeout.connect(update)
    TIMER.start()

    arcade.run()


def change_scene_to_file(file_path: str):
    print(f'Editor;:change_scene_to_file;:')
    scene = Scene('none')
    scene.from_json(file_path)
    scene.setup(project['screen_width'], project['screen_height'])
    scene.init()
    set_scene(scene)
    update()


def set_scene(_scene: Scene) -> None:
    global scene
    Drawing.set_scene(_scene)
    SceneEditorModule.set_scene(_scene)
    EditorLogic.set_scene(_scene)
    SCENE_EDITOR.setup(_scene)
    scene = _scene
    update()