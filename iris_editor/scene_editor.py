from irclasses.scene import *
from irclasses.entities import *
import arcade

scene: Scene = None


def add_sprite_to_scene() -> None:
    global scene
    if scene:
        sprite = arcade.Sprite("assets/images/no_texture.png")
        scene.sprites.append(sprite)


def add_enemy_to_scene() -> None:
    global scene
    if scene:
        enemy = Enemy("assets/images/no_texture.png",)
        scene.enemys.append(enemy)


def set_scene(_scene: Scene):
    global scene
    scene = _scene