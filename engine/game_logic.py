"""Модуль, отвечающий за игровую логику"""
import arcade
from irclasses.scene import Scene
PLAYER_SPEED = 300
scene: Scene = None


def init():
    pass


def update(delta_time):
    scene.player.center_x += scene.player.change_x * delta_time
    scene.player.center_y += scene.player.change_y * delta_time


def on_key_press(self, key, modifiers):
    # symbol — нажатая клавиша (значение из arcade.key)
    # modifiers — битовая маска (Shift, Ctrl, Alt и т.п.)
    if key == arcade.key.D:
        scene.player.change_x = PLAYER_SPEED
    elif key == arcade.key.A:
        scene.player.change_x = -PLAYER_SPEED
    elif key == arcade.key.W:
        scene.player.change_y = PLAYER_SPEED
    elif key == arcade.key.S:
        scene.player.change_y = -PLAYER_SPEED  


def on_key_release(self, key, modifiers):
    # symbol — клавиша, которая была отпущена
    # modifiers — битовая маска (Shift, Ctrl, Alt и т.п.)
    if key in (arcade.key.D, arcade.key.A):
        scene.player.change_x = 0
    elif key in (arcade.key.W, arcade.key.S):
        scene.player.change_y = 0


def on_mouse_press(self, x, y, button, modifiers):
    pass


def on_mouse_drag(self, x, y, dx, dy, buttons, modifiers):
    pass


def on_mouse_release(self, x, y, button, modifiers):
    pass


def set_scene(_scene: Scene):
    global scene
    scene = _scene