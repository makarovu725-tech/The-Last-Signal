from irclasses.scene import *
from irclasses.entities import *

from libs.signal import *
import arcade

scene: Scene = None
update = Signal(Scene)


def get_sprite(texture: str) -> arcade.Sprite:
    sprite = arcade.Sprite(texture)
    sprite.z_index = 0
    return sprite


def add_sprite_to_scene() -> None:
    global scene
    if scene:
        sprite = get_sprite("assets/images/no_texture.png")
        sprite.entity_name = "NewSprite"
        scene.sprites.append(sprite)
    update.emit(scene)


def add_sprite_to_scene() -> None:
    global scene
    if scene:
        sprite = get_sprite("assets/images/no_texture.png")
        sprite.entity_name = "NewSprite"
        scene.sprites.append(sprite)
    update.emit(scene)


def add_light_to_scene() -> None:
    global scene
    if scene:
        light = CurcleLight()
        light.entity_name = "CurcleLight"
        scene.lights.append(light)
    update.emit(scene)


def add_spot_light_to_scene() -> None:
    global scene
    if scene:
        light = SpotLight()
        light.entity_name = "SpotLight"
        scene.lights.append(light)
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
        wall = get_sprite("assets/images/no_texture.png")
        wall.entity_name = "NewWall"
        scene.walls.append(wall)
    update.emit(scene)


def set_scene(_scene: Scene):
    global scene
    scene = _scene


def delete_sprite(sprite: arcade.Sprite):
    if isinstance(sprite, Player):
        return
    sprite.sprite_lists[0].remove(sprite)
    update.emit(scene)


def copy_sprite(sprite: arcade.Sprite):
    if sprite is None or not sprite.sprite_lists:
        return
    if isinstance(sprite, Player):
        return

    sprite_list = sprite.sprite_lists[0]

    new_sprite = type(sprite)(
        path_or_texture=sprite.texture,
        scale=1,
        center_x=sprite.center_x + 20,
        center_y=sprite.center_y + 20,
        angle=sprite.angle
    )

    new_sprite.scale = sprite.scale
    new_sprite.entity_name = sprite.entity_name

    # Копирование характеристик врага
    if isinstance(sprite, Enemy):
        new_sprite.speed = sprite.speed
        new_sprite.velocity_y = sprite.velocity_y
    
    new_sprite.z_index = sprite.z_index

    sprite_list.append(new_sprite)

    update.emit(scene)