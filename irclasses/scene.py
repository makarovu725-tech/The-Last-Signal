from dataclasses import dataclass
from irclasses.entities import Player
import arcade
import json
#Константы
WIDTH = 1920
HEIGHT = 1080

@dataclass
class Scene:
    player: Player = None
    camera: arcade.Camera2D = None
    player_list: arcade.SpriteList = arcade.SpriteList()
    generator: arcade.SpriteList = arcade.SpriteList()
    guns: arcade.SpriteList = arcade.SpriteList()
    bullets: arcade.SpriteList = arcade.SpriteList()
    enemys: arcade.SpriteList = arcade.SpriteList()
    walls: arcade.SpriteList = arcade.SpriteList()
    sprites: arcade.SpriteList = arcade.SpriteList()
    effects: arcade.SpriteList = arcade.SpriteList()
    exits: arcade.SpriteList = arcade.SpriteList()
    _is_init: bool = False

    def from_json(self, path: str):
        with open(path, encoding='utf8') as f:
            d: dict = json.load(f)

        # Игрок
        self.player = Player(d['player']['texture'], 1,
                             d['player']['pos'][0],
                             d['player']['pos'][1])
        self.player_list.append(self.player)

        # Стандартные спрайты
        if 'sprites' in d.keys():
            for json_sprite in d['sprites']:
                sprite = arcade.Sprite(json_sprite['texture'],
                                       json_sprite['scale'],
                                       json_sprite['pos'][0],
                                       json_sprite['pos'][1])
                if not json_sprite['center']:
                    sprite.center_x += sprite.width / 2
                    sprite.center_y += sprite.height / 2
                self.sprites.append(sprite)

        # Враги
        if 'enemys' in d.keys():
            for json_sprite in d['enemys']:
                sprite = arcade.Sprite(json_sprite['texture'],
                                       json_sprite['scale'],
                                       json_sprite['pos'][0],
                                       json_sprite['pos'][1])
                self.enemys.append(sprite)
                
        # Пол
        floor = arcade.Sprite("assets/images/warehouse/floor.png", 1)
        floor.center_x = WIDTH / 2
        floor.center_y = floor.height / 2
        self.walls.append(floor)


    def setup(self):
        self.camera = arcade.Camera2D()

    def init(self):
        if not self.player:
            return
        if not self.camera:
            return
        if not self.player_list:
            return
        if not self.generator:
            return
        if not self.guns:
            return
        if not self.bullets:
            return
        if not self.enemys:
            return
        if not self.walls:
            return
        if not self.sprites:
            return
        if not self.effects:
            return
        if not self.exits:
            return
        _is_init = True