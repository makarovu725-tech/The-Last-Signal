"""Выбор уровней"""
from irclasses.scene import *
import json
import os

levels_folder: str = "assets/levels/"
project: dict = None


def init(_project: dict):
    global project
    project = _project


def get_scenes() -> list[str]:
    return list(filter(lambda x: x.rsplit('.')[-1] == 'json', os.listdir(levels_folder)))


def get_scene(level_name: str, window: arcade.Window) -> Scene:
    scene = Scene()
    scene.setup(project['window']['screen_width'], project['window']['screen_height'], window)
    scene.from_json(levels_folder + level_name)
    scene.init()
    return scene


def save_scene(scene: Scene, path="") -> None:
    print(f'SceneSelector;:save_scene;: "scene" = "{scene.scene_name}", "scene_path" = "{scene.path}";;')
    if scene.path:
        scene.to_json(scene.path)
        print(f'SceneSelector;:save_scene;: Сцена сохранена;;')
        return
    if path:
        scene.to_json(path)
        print(f'SceneSelector;:save_scene;: Сцена сохранена;;')
        return
    print(f'SceneSelector;:save_scene;: По какой-то причине не удалось сохранить сцену;;')


def set_folder(folder_path: str):
    global levels_folder
    print(f'SceneSelector;:set_folder;: "folder_path" = "{folder_path}";;')
    levels_folder = folder_path
    print(f'SceneSelector;:set_folder;: В папке обаружены уровни:{get_scenes()};;')