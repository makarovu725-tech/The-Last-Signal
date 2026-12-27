from irclasses.scene import *
from irclasses.entities import *

from libs.signal import *

import arcade

scene: Scene = None
update = Signal(Scene)

def add_sprite_to_scene() -> None:
    global scene
    if scene:
        sprite = arcade.Sprite("assets/images/no_texture.png")
        scene.sprites.append(sprite)
    update.emit(scene)


def add_enemy_to_scene() -> None:
    global scene
    global update
    if scene:
        enemy = Enemy("assets/images/no_texture.png",)
        scene.enemys.append(enemy)
    update.emit(scene)


def set_scene(_scene: Scene):
    global scene
    scene = _scene