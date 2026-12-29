from dataclasses import dataclass
from irclasses.entities import *
from pathlib import Path
import arcade
import json

PROJECT_ROOT = Path(__file__).resolve().parent.parent


@dataclass
class Scene:
    scene_name: str = "none"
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
    lights: list = None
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
        self.lights = [].copy()
        if self.player and len(self.player_list) == 0:
            self.player_list.append(self.player)

    def from_json(self, path: str):
        print(f'Scene;:from_json;: Сцена считывается из json файла;;')
        self.path = path
        try:
            with open(path, encoding='utf8') as f:
                d: dict = json.load(f)
        except FileNotFoundError as e:
            print(f'ПРи загрузке сцены произошла ошибка: {e}')

        # имя сцены
        self.scene_name = d['name']

        # Игрок
        self.player = Player(d['player']['texture'],
                             1,
                             d['player']['pos'][0],
                             d['player']['pos'][1],
                             0,
                             d['player']['name'])
        self.player.z_index = d['player']['z']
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
                sprite.z_index = json_sprite['z']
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
                enemy.z_index = json_sprite['z']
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
                wall.z_index = json_sprite['z']
                self.walls.append(wall)

        print(f'Scene;:from_json;: Сцена прочитана;;')

    def to_json(self, file_path: str):
        root = {}

        # имя сцены
        root['name'] = self.scene_name
        
        # Игрок
        pos = [self.player.center_x, self.player.center_y]
        scale = [self.player.scale_x, self.player.scale_y]
        texture_path = Path(self.player.texture.file_path).resolve().relative_to(PROJECT_ROOT).as_posix()
        root["player"] = {"name": self.player.entity_name, "pos": pos, "scale": scale, "texture": texture_path, "z": self.player.z_index}

        # Стандартные спрайты
        sprites_arr = []
        for sprite in self.sprites:
            pos = [sprite.center_x, sprite.center_y]
            scale = [sprite.scale_x, sprite.scale_y]
            texture_path = Path(sprite.texture.file_path).resolve().relative_to(PROJECT_ROOT).as_posix()
            sprites_arr.append({"name": sprite.entity_name, "pos": pos, "scale": scale, "texture": texture_path, "z": sprite.z_index})
        root["sprites"] = sprites_arr

        # Враги
        enemy_arr = []
        for enemy in self.enemys:
            pos = [enemy.center_x, enemy.center_y]
            scale = [enemy.scale_x, enemy.scale_y]
            texture_path = Path(enemy.texture.file_path).resolve().relative_to(PROJECT_ROOT).as_posix()
            enemy_arr.append({"name": enemy.entity_name, "pos": pos, "scale": scale, "texture": texture_path, "z": enemy.z_index})
        root["enemys"] = enemy_arr

        # Стены
        wall_arr = []
        for wall in self.walls:
            pos = [wall.center_x, wall.center_y]
            scale = [wall.scale_x, wall.scale_y]
            texture_path = Path(wall.texture.file_path).resolve().relative_to(PROJECT_ROOT).as_posix()
            wall_arr.append({"name": wall.entity_name, "pos": pos, "scale": scale, "texture": texture_path, "z": wall.z_index})
        root["walls"] = wall_arr

        with open(file_path, mode='w', encoding='utf8') as f:
            json.dump(root, f, indent=4, ensure_ascii=False)

    def setup(self, width: int, height: int):
        self.camera = arcade.Camera2D()
        if self.player and len(self.player_list) == 0:
            self.player_list.append(self.player)
        
        self.camera = arcade.Camera2D(
            projection=arcade.LRBT(
                -width // 2, width // 2,
                -height // 2, height // 2
            )
        )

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