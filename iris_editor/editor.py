from PyQt6.QtWidgets import QApplication

from engine import drawing as Drawing
from irclasses.scene import *

from iris_editor.scene_selector_window import *
from iris_editor import scene_selector as SceneSelector

from iris_editor.scene_editor_window import *
from iris_editor import scene_editor as SceneEditorModule

from iris_editor import object_editor as ObjectEditor
from iris_editor.object_editor_window import *

from libs.signal import *

import arcade
import sys

APP = None
LEVEL_WINDOW = None
SCENE_EDITOR = None
OBJECT_EDITOR = None

scene: Scene


def init() -> None:
    global APP
    global LEVEL_WINDOW
    global SCENE_EDITOR
    global OBJECT_EDITOR

    APP = QApplication(sys.argv)

    LEVEL_WINDOW = LevelSelector(APP)
    LEVEL_WINDOW.setup(SceneSelector.get_scenes())

    SCENE_EDITOR = SceneEditor(APP)
    SCENE_EDITOR.enemy_action.triggered.connect(SceneEditorModule.add_enemy_to_scene)
    SCENE_EDITOR.sprite_action.triggered.connect(SceneEditorModule.add_sprite_to_scene)
    SceneEditorModule.update.connect(SCENE_EDITOR.setup)

    OBJECT_EDITOR = ObjectEditorWindow(APP)

    for btn in LEVEL_WINDOW.buttons:
        btn.clicked.connect(lambda checked=False, arg=btn.text(): set_scene(SceneSelector.get_scene(arg)))

    Drawing.init(None, None, None)
    Drawing.closed.connect(APP.quit)


def init_editor_ui(all) -> None:
    global APP
    global LEVEL_WINDOW
    global OBJECT_EDITOR

    LEVEL_WINDOW.show()
    SCENE_EDITOR.show()
    OBJECT_EDITOR.show()
    sys.exit(APP.exec())


def start() -> None:
    arcade.schedule(init_editor_ui, 0.1)
    arcade.run()


def set_scene(_scene: Scene) -> None:
    global scene
    Drawing.set_scene(_scene)
    SceneEditorModule.set_scene(_scene)
    SCENE_EDITOR.setup(_scene)
    scene = _scene