"""Выбор уровней"""
import os

levels_folder: str = "assets/levels"


def get_scenes() -> list[str]:
    return os.listdir(levels_folder)


def get_scene(level_name: str) -> dict:
    pass


def save_scene(scene: dict) -> None:
    pass