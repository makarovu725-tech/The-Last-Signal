from irclasses.entities import *
from irclasses.light import *
from libs.arcade_cache_list import *
from irclasses.weapon import Weapon

from dataclasses import dataclass
from pathlib import Path
import arcade
from arcade.future.light import Light
import json
import random
import string

PROJECT_ROOT = Path(__file__).resolve().parent.parent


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
    lights: LightList = None
    spot_lights: LightList = None
    path = ""
    _is_init: bool = False
    _cache: str = ''
    window = None

    _cache_fields = {
        "scene_name", "player",
        "camera", "generator",
        "guns", "bullets",
        "enemys", "walls",
        "sprites", "effects",
        "exits", "lights",
        "spot_lights", "path"
    }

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
        self.lights = LightList(self)
        self.lights.changed.connect(self._recalculare_cache)
        self.spot_lights = LightList(self)
        self.spot_lights.changed.connect(self._recalculare_cache)
        if self.player and len(self.player_list) == 0:
            self.player_list.append(self.player)
        self._recalculare_cache()

    def _recalculare_cache(self, length: int = 10):
        characters = string.ascii_letters + string.digits
        self._cache = ''.join(random.choices(characters, k=length))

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
        self.player_list.append(self.player)

        #Оружие
        self.player.weapon = Weapon(
        owner=self.player,
        bullets=self.bullets,
        bullet_texture="assets/images/bullets/bullet.png",
        bullet_speed=1000,
        damage=30,
        fire_rate=5)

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

        self.update()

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

    def setup(self, width: int, height: int, window: arcade.Window):
        self.window = window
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

    def update(self):
        self._recalculare_cache()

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
        self._is_init = True

    def __setattr__(self, name, value):
        old_value = getattr(self, name, None)

        super().__setattr__(name, value)

        if (name in self._cache_fields and old_value != value and "_cache" in self.__dict__):
            self._recalculare_cache()