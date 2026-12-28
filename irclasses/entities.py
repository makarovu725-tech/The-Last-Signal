"""Я решил сложить все эти классы в один скрипт, потому что так удобнее"""
import arcade


class Entity(arcade.Sprite):
    def __init__(self, path_or_texture = 'assets/images/no_texture.png', scale = 1, center_x = 0, center_y = 0, angle = 0, entity_name='Entity', **kwargs):
        super().__init__(path_or_texture, scale, center_x, center_y, angle, **kwargs)
        self.entity_name = entity_name


class Player(Entity):
    def __init__(self, path_or_texture=None, scale=1, center_x=0, center_y=0, angle=0, entity_name='Entity', **kwargs):
        super().__init__(path_or_texture, scale, center_x, center_y, angle, entity_name, **kwargs)


class Enemy(Entity):
    def __init__(self, path_or_texture=None, scale=1, center_x=0, center_y=0, angle=0, entity_name='Entity', **kwargs):
        super().__init__(path_or_texture, scale, center_x, center_y, angle, entity_name, **kwargs)
