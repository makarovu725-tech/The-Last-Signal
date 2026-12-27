from PyQt6.QtWidgets import QApplication

from engine import drawing as Drawing
from irclasses.scene import *

from iris_editor.scenes_window import *
from iris_editor import scenes as Scenes

import arcade
import sys

APP = None
LEVEL_WINDOW = None

scene: Scene


def init():
    global APP
    global LEVEL_WINDOW
    APP = QApplication(sys.argv)
    LEVEL_WINDOW = LevelSelector(APP)
    LEVEL_WINDOW.setup(Scenes.get_scenes())
    Drawing.init(None, None, None)

    



def start():
    arcade.run()


def set_scene(_scene: Scene):
    global scene
    Drawing.set_scene(_scene)
    scene = _scene