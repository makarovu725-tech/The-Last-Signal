from irclasses.scene import *
from irclasses.entities import *

from libs.signal import *

import copy

import arcade

scene: Scene = None
update = Signal(Scene)

def add_sprite_to_scene() -> None:
    global scene
    if scene:
        sprite = arcade.Sprite("assets/images/no_texture.png")
        sprite.entity_name = "NewSprite"
        scene.sprites.append(sprite)
    update.emit(scene)


def add_enemy_to_scene() -> None:
    global scene
    global update
    if scene:
        enemy = Enemy("assets/images/no_texture.png")
        scene.enemys.append(enemy)
    update.emit(scene)


def add_wall_to_scene() -> None:
    global scene
    global update
    if scene:
        wall = arcade.Sprite("assets/images/no_texture.png")
        wall.entity_name = "NewWall"
        scene.walls.append(wall)
    update.emit(scene)


def set_scene(_scene: Scene):
    global scene
    scene = _scene


def delete_sprite(sprite: arcade.Sprite):
    sprite.sprite_lists[0].remove(sprite)
    update.emit(scene)


def copy_sprite(sprite: arcade.Sprite):
    sprite.sprite_lists[0].append(copy.deepcopy(sprite))
    update.emit(scene)