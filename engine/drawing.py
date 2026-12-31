import arcade

from engine.views import *
from engine.draw_engines import *

from irclasses.scene import *
from libs.signal import *

WINDOW = None
WIDTH = 1920
HEIGHT = 1080
UI_CAMERA = None
scene: Scene = None
closed = Signal()


def init(update_def, key_press_def, key_release_def, mouse_press_def,
         mouse_drag_def, mouse_release_def, width = 1920, height = 1080,
         title = "The Last Signal", resizeble=False, fullscreen=True, vsync=True,
         drawing_engine="AdvancedRenderer",
         atmosphere_color: list | tuple = (64, 64, 64)):
    """Инициализирует модуль отрисовки"""
    global WINDOW
    global WIDTH
    global HEIGHT
    global UI_CAMERA

    arcade.enable_timings()
    draw_def = BasicRenderer()

    if drawing_engine == "AdvancedRenderer":
        draw_def = AdvancedRenderer()
    elif drawing_engine == "StandardRenderer":
        draw_def = StandardRenderer()
    elif drawing_engine == "BasicRenderer":
        draw_def = BasicRenderer()

    WINDOW = GameView(draw_def, closed, update_def, key_press_def, key_release_def, mouse_press_def,
                      mouse_drag_def, mouse_release_def, width, height, title, resizeble,
                      fullscreen, vsync, atmosphere_color)
    WIDTH = width
    HEIGHT = height
    UI_CAMERA = arcade.Camera2D()


def update():
    WINDOW.refresh()


def set_scene(_scene: Scene):
    print(f'Drawing;:set_scene;: Установлена сцена;;')
    global scene
    scene = _scene
    WINDOW.setup(_scene)