"""Я решил сложить все эти классы в один скрипт, потому что так удобнее"""
import arcade


class Entitie(arcade.Sprite):
    def __init__(self, path_or_texture = None, scale = 1, center_x = 0, center_y = 0, angle = 0, **kwargs):
        super().__init__(path_or_texture, scale, center_x, center_y, angle, **kwargs)


class Player(Entitie):
    def __init__(self, path_or_texture=None, scale=1, center_x=0, center_y=0, angle=0, **kwargs):
        super().__init__(path_or_texture, scale, center_x, center_y, angle, **kwargs)
        pass


class Enemy(Entitie):
    pass