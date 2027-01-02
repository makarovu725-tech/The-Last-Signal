"""Я решил сложить все эти классы в один скрипт, потому что так удобнее"""
import arcade
import math
from pathlib import Path
from libs.classes_converter import *
from libs.signal import *

PROJECT_ROOT = Path(__file__).resolve().parent.parent


class IrisObject(arcade.Sprite):
    """Базовый объект"""
    editor_transcription: str = 'IrisObject - Простой обьект наследуемый от arcade.Sprite. Реализует z_index, entity_name и загрузку/сохранение json'
    editor_fields: dict[str, callable] = {}
    editor_tags: dict[str, str] = {'texture': 'texture'}

    _cache_fields = {
        "start_x", "start_y",
        "end_x", "end_y",
        "start_radius", "end_radius",
        "steps", "color", "mode"
    }

    def __init__(self, path_or_texture='assets/images/no_texture.png', scale=1, center_x=0, center_y=0, angle=0, entity_name='Entity', z_index=0, **kwargs):
        super().__init__(path_or_texture, scale, center_x, center_y, angle, **kwargs)
        self.editor_fields = {
            'entity_name': lambda arg: setattr(self, 'entity_name', arg),
            'texture': lambda arg: setattr(self, 'texture', arcade.load_texture(arg)),
            'center_x': lambda arg: setattr(self, 'center_x', str_to_float(arg)),
            'center_y': lambda arg: setattr(self, 'center_y', str_to_float(arg)),
            'angle': lambda arg: setattr(self, 'angle', str_to_float(arg)),
            'z_index': lambda arg: setattr(self, 'z_index', str_to_int(arg))
        }
        self.changet = Signal()
        self.entity_name = entity_name
        self.z_index = z_index
        self.sync_hit_box_to_texture()

    def from_json(self, json: dict) -> None:
        self.entity_name = json.get("name", "Entity")
        self.z_index = json.get("z_index", 0)
        self.center_x = json.get("pos", [0, 0])[0]
        self.center_y = json.get("pos", [0, 0])[1]
        self.scale_x = json.get("scale", [0, 0])[1]
        self.scale_y = json.get("scale", [0, 0])[1]
        self.angle = json.get("angle", 0)
        self.texture = arcade.load_texture(json.get("texture", "assets/images/no_texture.png"))
        self.sync_hit_box_to_texture()

    def to_json(self) -> dict:
        d = {"name": self.entity_name, "pos": [self.center_x, self.center_y],
        "scale": [self.scale_x, self.scale_y], "angle": self.angle,
        "texture": str(Path(self.texture.file_path).resolve().relative_to(PROJECT_ROOT).as_posix()),
        "z_index": self.z_index}
        return d

    def __lt__(self, other):
        if not isinstance(other, arcade.Sprite):
            return NotImplemented
        return self.z_index < other.z_index

    def __gt__(self, other):
        if not isinstance(other, arcade.Sprite):
            return NotImplemented
        return self.z_index > other.z_index

    def __setattr__(self, name, value):
        old_value = getattr(self, name, None)

        super().__setattr__(name, value)

        if name == 'z_index' and value != old_value:
            self.changet.emit()


class Entity(IrisObject):
    """Базовая сущность"""
    def __init__(self, path_or_texture='assets/images/no_texture.png', scale=1, center_x=0, center_y=0, angle=0, entity_name='Entity', z_index=0, **kwargs):
        super().__init__(path_or_texture, scale, center_x, center_y, angle, entity_name, z_index, **kwargs)


class Player(Entity):
    """Игрок"""
    def __init__(self, path_or_texture='assets/images/no_texture.png', scale=1, center_x=0, center_y=0, angle=0, entity_name='Entity', z_index=0, health=100, max_health=100, **kwargs):
        super().__init__(path_or_texture, scale, center_x, center_y, angle, entity_name, z_index, **kwargs)
        self.health = health
        self.max_health = max_health
        self.weapon = None

    def take_damage(self, damage):
        self.health = max(0, self.health - damage)
        print(f'Враг аттакует, текущее здоровье:{self.health}')


class Enemy(Entity):
    """Враг"""
    def __init__(self, path_or_texture='assets/images/no_texture.png', scale=1, center_x=0, center_y=0, angle=0, entity_name='Entity', speed=180, **kwargs):
        super().__init__(path_or_texture, scale, center_x, center_y, angle, entity_name, **kwargs)

        # Передвижение и физика
        self.speed = speed
        self.velocity_y = 0
        self.is_on_ground = True

        # Характеристики обнаружения и атаки
        self.detection_range = 600
        self.attack_range = 50
        self.damage = 10

        # Перезарядка атаки
        self.attack_cooldown = 1.0
        self.attack_timer = 0

        # Состояние AI
        self.state = "idle"


class Bullet(Entity):
    def __init__(self, path_or_texture = None, scale = 1, center_x = 0, center_y = 0, angle = 0, speed = 1000,
                  damage = 30, owner = None, lifetime = 5.0, **kwargs):
        super().__init__(path_or_texture, scale, center_x, center_y, angle, **kwargs)
        self.speed = speed
        self.damage = damage
        self.owner = owner
        self.lifetime = lifetime
        self.velocity_x = 0
        self.velocity_y = 0

    #Задаёт пуле направление полёта.
    def set_direction(self, target_x, target_y):
        dx = target_x - self.center_x
        dy = target_y - self.center_y
        distance = math.hypot(dx, dy)
        #Проверяем что не ноль и нормализуем скорость
        if distance != 0:
            direction_x = dx / distance
            direction_y = dy / distance

            #Получаем текущую скорость
            self.velocity_x = direction_x * self.speed
            self.velocity_y = direction_y * self.speed

    def update(self, delta_time):
        self.center_x = self.center_x + self.velocity_x * delta_time
        self.center_y = self.center_y + self.velocity_y * delta_time
        self.lifetime -= delta_time
        if self.lifetime <= 0: 
            self.remove_from_sprite_lists()

        