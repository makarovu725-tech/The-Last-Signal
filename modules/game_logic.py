"""Модуль, отвечающий за игровую логику"""
from irclasses.scene import *

scene: Scene = None


def init():
    pass


def update(delta_time):
    print(delta_time)


def on_key_press(window, symbol, modifiers):
    # symbol — нажатая клавиша (значение из arcade.key)
    # modifiers — битовая маска (Shift, Ctrl, Alt и т.п.)
    pass


def on_key_release(window, symbol, modifiers):
    # symbol — клавиша, которая была отпущена
    # modifiers — битовая маска (Shift, Ctrl, Alt и т.п.)
    pass


def set_scene(_scene: Scene):
    global scene
    scene = _scene