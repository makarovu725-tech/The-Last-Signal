"""Движок игры, мост между drawing и game_logic"""
from engine import drawing as Drawing
from engine import game_logic as GameLogic
from irclasses.scene import *
import arcade
import json

scene: Scene | None = None


project = {}


def init():
    global project
    project = load_project()
    print(f'Engine;:init;:')
    print("Iris Engine 2026 - Все права защищены")
    GameLogic.init()
    Drawing.init(GameLogic.update, GameLogic.on_key_press,
                 GameLogic.on_key_release,GameLogic.on_mouse_press,
                 GameLogic.on_mouse_drag, GameLogic.on_mouse_release,
                 get_window_settings()['screen_width'],
                 get_window_settings()['screen_height'],
                 get_project_settings()['name'],
                 get_window_settings()['resizeble'],
                 get_window_settings()['fullscreen'],
                 get_window_settings()['vsync'],
                 get_render_settings()['draw_engine'],
                 get_render_settings()['atmosphere_color'])


def change_scene_to_file(file_path: str):
    print(f'Engine;:change_scene_to_file;:')
    scene = Scene()
    scene.setup(get_window_settings()['screen_width'],
                get_window_settings()['screen_height'],
                Drawing.WINDOW)
    scene.from_json(file_path)
    scene.init()
    set_scene(scene)


def set_scene(_scene: Scene):
    global scene
    Drawing.set_scene(_scene)
    GameLogic.set_scene(_scene)
    scene = _scene


def get_screen_size() -> list[int, int]:
    return Drawing.WIDTH, Drawing.HEIGHT


def get_project() -> dict:
    return project


def load_project() -> dict:
    print(f'Engine;:load_project;:')
    with open("engine_settings.json", encoding='utf8') as f:
        return json.load(f)
    return project


def get_window_settings() -> dict:
    return project['window']


def get_project_settings() -> dict:
    return project['project']


def get_render_settings() -> dict:
    return project['render']


def start():
    print(f'Engine;:start;:')
    change_scene_to_file(get_project_settings()["main_scene"])
    arcade.run()