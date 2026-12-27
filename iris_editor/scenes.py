"""Выбор уровней"""
from irclasses.scene import *
import json
import os

levels_folder: str = "assets/levels/"


def get_scenes() -> list[str]:
    return os.listdir(levels_folder)


def get_scene(level_name: str) -> Scene:
    scene = Scene()
    scene.from_json(levels_folder + level_name)
    scene.setup()
    scene.init()
    return scene


def save_scene(level_name: str, scene: dict) -> None:
    with open(levels_folder + level_name, encoding='utf8', mode='w') as f:
        json.dump(scene, f, ensure_ascii=False)