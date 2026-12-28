from dataclasses import dataclass
from irclasses.entities import *
import arcade
import json

@dataclass
class Scene:
    player: Player = None
    camera: arcade.Camera2D = None
    generator = None
    guns: arcade.SpriteList = None
    bullets: arcade.SpriteList = None
    enemys: arcade.SpriteList = None
    walls: arcade.SpriteList = None
    sprites: arcade.SpriteList = None
    effects: arcade.SpriteList = None
    exits: arcade.SpriteList = None
    path = ""
    _is_init: bool = False

    def __post_init__(self):
        self.player_list: arcade.SpriteList = arcade.SpriteList()
        self.generator: arcade.SpriteList = arcade.SpriteList()
        self.guns: arcade.SpriteList = arcade.SpriteList()
        self.bullets: arcade.SpriteList = arcade.SpriteList()
        self.enemys: arcade.SpriteList = arcade.SpriteList()
        self.walls: arcade.SpriteList = arcade.SpriteList()
        self.sprites: arcade.SpriteList = arcade.SpriteList()
        self.effects: arcade.SpriteList = arcade.SpriteList()
        self.exits: arcade.SpriteList = arcade.SpriteList()
        if self.player and len(self.player_list) == 0:
            self.player_list.append(self.player)

    def from_json(self, path: str):
        print(f'Scene;:from_json;: Сцена считывается из json файла;;')
        self.path = path
        with open(path, encoding='utf8') as f:
            d: dict = json.load(f)

        # Игрок
        self.player = Player(d['player']['texture'],
                             1,
                             d['player']['pos'][0],
                             d['player']['pos'][1],
                             0,
                             d['player']['name'])
        self.player.scale_x = d['player']['scale'][0]
        self.player.scale_y = d['player']['scale'][1]
        self.player_list.append(self.player)

        # Стандартные спрайты
        if 'sprites' in d.keys():
            for json_sprite in d['sprites']:
                sprite = arcade.Sprite(json_sprite['texture'],
                                       json_sprite['scale'],
                                       json_sprite['pos'][0],
                                       json_sprite['pos'][1])
                sprite.scale_x = json_sprite['scale'][0]
                sprite.scale_y = json_sprite['scale'][1]
                sprite.entity_name = json_sprite['name']
                self.sprites.append(sprite)

        # Враги
        if 'enemys' in d.keys():
            for json_sprite in d['enemys']:
                enemy = Enemy(json_sprite['texture'],
                               1,
                               json_sprite['pos'][0],
                               json_sprite['pos'][1],
                               0,
                               json_sprite['name'])
                enemy.scale_x = json_sprite['scale'][0]
                enemy.scale_y = json_sprite['scale'][1]
                self.enemys.append(enemy)

        # Стены
        if 'walls' in d.keys():
            for json_sprite in d['walls']:
                wall = arcade.Sprite(json_sprite['texture'],
                                       1,
                                       json_sprite['pos'][0],
                                       json_sprite['pos'][1])
                wall.scale_x = json_sprite['scale'][0]
                wall.scale_y = json_sprite['scale'][1]
                wall.entity_name = json_sprite['name']
                self.walls.append(wall)

        print(f'Scene;:from_json;: Сцена прочитана;;')

    def to_json(self, file_path: str):
        root = {}
        # Игрок
        pos = [self.player.center_x, self.player.center_y]
        pass

        # Стандартные спрайты

        # Враги

        # Стены

    def setup(self):
        self.camera = arcade.Camera2D()
        if self.player and len(self.player_list) == 0:
            self.player_list.append(self.player)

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