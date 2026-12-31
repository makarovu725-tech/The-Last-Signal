from irclasses.entities import *
from libs.arcade_cache_list import *

from dataclasses import dataclass
from pathlib import Path
import arcade
from arcade.future.light import Light
import json
import random
import string

PROJECT_ROOT = Path(__file__).resolve().parent.parent


class CurcleLight(Light):
    """Свет шаром"""
    def __init__(self, center_x=0, center_y=0, radius=50.0, color=arcade.color.WHITE, mode='soft', entity_name="CurcleLight"):
        super().__init__(center_x, center_y, radius, color, mode)
        self.entity_name = entity_name

    def from_json(self, json: dict) -> None:
        self.center_x = json.get("center_x", 0)
        self.center_y = json.get("center_y", 0)
        self.radius = json["radius"]
        #self.color = json.get("color", arcade.color.WHITE)
        self.mode = json.get("mode", 'soft')

    def to_json(self) -> dict:
        d = {
            "entity_name": self.entity_name,
            "center_x": self.center_x,
            "center_y": self.center_y,
            "radius": self.radius,
            "color": self.color,
            "mode": self.mode
            }
        return d


@dataclass
class SpotLight:
    """Свет конусом"""
    start_x: float
    start_y: float
    end_x: float
    end_y: float
    start_radius: float
    end_radius: float
    steps: int = 4
    color = arcade.color.WHITE
    mode = 'soft'
    entity_name = "SpotLight"

    def from_json(self, json: dict) -> None:
        self.start_x = json.get("start_x", 0)
        self.start_y = json.get("start_y", 0)
        self.end_x = json["end_x"]
        self.end_y = json["end_y"]
        self.start_radius = json["start_radius"]
        self.end_radius = json["end_radius"]
        self.color = json.get("color", arcade.color.WHITE)
        self.mode =json.get("mode", 'soft')

    def to_json(self) -> dict:
        d = {"entity_name": self.entity_name, "start_x": self.start_x,
        "start_y": self.start_y, "end_x": self.end_x, "end_y": self.end_y,
        "start_radius": self.start_radius, "end_radius": self.end_radius,
        "color": self.color, "mode": self.mode}
        return d


@dataclass
class Scene:
    scene_name: str = "none"
    player: Player = None
    camera: arcade.Camera2D = None
    generator = None
    guns: SpriteListCache = None
    bullets: SpriteListCache = None
    enemys: SpriteListCache = None
    walls: SpriteListCache = None
    sprites: SpriteListCache = None
    effects: SpriteListCache = None
    exits: SpriteListCache = None
    lights: list[arcade.future.light.Light] = None
    spot_lights: list[SpotLight] = None
    path = ""
    _is_init: bool = False
    _cache: str = ''

    def __post_init__(self):
        self.player_list: SpriteListCache = SpriteListCache()
        self.player_list.cache_changet.connect(self._recalculare_cache)
        self.generator: SpriteListCache = SpriteListCache()
        self.generator.cache_changet.connect(self._recalculare_cache)
        self.guns: SpriteListCache = SpriteListCache()
        self.guns.cache_changet.connect(self._recalculare_cache)
        self.bullets: SpriteListCache = SpriteListCache()
        self.bullets.cache_changet.connect(self._recalculare_cache)
        self.enemys: SpriteListCache = SpriteListCache()
        self.enemys.cache_changet.connect(self._recalculare_cache)
        self.walls: SpriteListCache = SpriteListCache()
        self.walls.cache_changet.connect(self._recalculare_cache)
        self.sprites: SpriteListCache = SpriteListCache()
        self.sprites.cache_changet.connect(self._recalculare_cache)
        self.effects: SpriteListCache = SpriteListCache()
        self.effects.cache_changet.connect(self._recalculare_cache)
        self.exits: SpriteListCache = SpriteListCache()
        self.exits.cache_changet.connect(self._recalculare_cache)
        self.lights = [].copy()
        self.spot_lights = [].copy()
        if self.player and len(self.player_list) == 0:
            self.player_list.append(self.player)
        self._recalculare_cache

    def _recalculare_cache(self, length: int = 10):
        characters = string.ascii_letters + string.digits
        self._cache = ''.join(random.choices(characters, k=length))
        self.cache_changet.emit()

    def get_cache(self) -> str:
        return self._cache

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
        self.player = Player()
        self.player.from_json(d['player'])

        # Стандартные спрайты
        if 'sprites' in d.keys():
            for json_sprite in d['sprites']:
                sprite = IrisObject()
                sprite.from_json(json_sprite)
                self.sprites.append(sprite)

        # Враги
        if 'enemys' in d.keys():
            for json_sprite in d['enemys']:
                enemy = Enemy()
                enemy.from_json(json_sprite)
                self.enemys.append(enemy)

        # Стены
        if 'walls' in d.keys():
            for json_sprite in d['walls']:
                wall = IrisObject()
                wall.from_json(json_sprite)
                self.walls.append(wall)

        # Простой свет
        if 'lights' in d.keys():
            for json_light in d['lights']:
                light = CurcleLight()
                light.from_json(json_light)
                self.lights.append(light)

        # Свет конусом
        if 'spot_lights' in d.keys():
            for json_light in d['spot_lights']:
                light = SpotLight(0, 0, 0, 0, 0, 0) # Создаём пустой свет
                light.from_json(json_light) # Задаём параметры из json
                self.spot_lights.append(light)

        print(f'Scene;:from_json;: Сцена прочитана;;')

    def to_json(self, file_path: str):
        root = {}

        # имя сцены
        root['name'] = self.scene_name
        
        # Игрок
        root["player"] = self.player.to_json()

        # Стандартные спрайты
        root["sprites"] = list(map(lambda x: x.to_json(), self.sprites))

        # Враги
        root["enemys"] = list(map(lambda x: x.to_json(), self.enemys))

        # Стены
        root["walls"] = list(map(lambda x: x.to_json(), self.walls))

        # Простой свет
        root["lights"] = list(map(lambda x: x.to_json(), self.lights))

        # Свет конусом
        root["spot_lights"] = list(map(lambda x: x.to_json(), self.spot_lights))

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