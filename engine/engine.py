"""Движок игры, мост между drawing и game_logic"""
from engine import drawing as Drawing
from engine import game_logic as GameLogic
from irclasses.scene import *
import arcade

scene: Scene


def init():
    print("Iris Engine 2026 - Все права защищены")
    GameLogic.init()
    Drawing.init(GameLogic.update, GameLogic.on_key_press,
                 GameLogic.on_key_release,GameLogic.on_mouse_press,
                 GameLogic.on_mouse_drag, GameLogic.on_mouse_release)


def set_scene(_scene: Scene):
    Drawing.set_scene(_scene)
    GameLogic.set_scene(_scene)


def get_screen_size() -> list[int, int]:
    return Drawing.WIDTH, Drawing.HEIGHT


def start():
    arcade.run()