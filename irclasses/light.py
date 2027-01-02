from dataclasses import dataclass, fields
from libs.arcade_cache_list import *
from libs.classes_converter import *

import arcade
from arcade.future.light import *


@dataclass
class CurcleLight(Light):
    """Свет шаром"""
    editor_transcription: str = 'Обычный свет наследуемый от arcade.future.light.Light'
    editor_fields: dict[str, callable] = None
    editor_tags = None

    def __init__(self, center_x=0, center_y=0, radius=50.0, color=arcade.color.WHITE, mode='soft', entity_name="CurcleLight"):
        super().__init__(center_x, center_y, radius, color, mode)
        self.entity_name = entity_name
        self.editor_fields = {'entity_name': lambda arg: setattr(self, 'entity_name', arg),
                              'center_x': lambda arg: setattr(self, 'center_x', str_to_float(arg)),
                              'center_y': lambda arg: setattr(self, 'center_y', str_to_float(arg)),
                              'radius': lambda arg: setattr(self, 'radius', str_to_float(arg)),
                              'color': lambda arg: setattr(self, 'color', str_to_int_tuple(arg)),
                              'mode': lambda arg: setattr(self, 'mode', arg),}
        self.editor_tags = {'color': 'color', 'mode': ['soft', 'hard']}
        self.changet = Signal()

    def from_json(self, json: dict) -> None:
        self.center_x = json.get("center_x", 0)
        self.center_y = json.get("center_y", 0)
        self.radius = json["radius"]
        self.color = json.get("color", arcade.color.WHITE)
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

    @property
    def center_x(self):
        return self._center_x

    @center_x.setter
    def center_x(self, value):
        self.position = (value, self._center_y)

    @property
    def center_y(self):
        return self._center_y

    @center_y.setter
    def center_y(self, value):
        self.position = (self._center_x, value)

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, value):
        self._color = value[:3]

        if self._light_layer:
            self._light_layer._rebuild = True

    @property
    def mode(self):
        return 'hard' if self._attenuation == Light.HARD else 'soft'

    @mode.setter
    def mode(self, value):
        if value not in ('hard', 'soft'):
            raise ValueError("Invalid light mode")

        self._attenuation = Light.HARD if value == 'hard' else Light.SOFT

        if self._light_layer:
            self._light_layer._rebuild = True


class SubSpotLight(Light):
    def __init__(self, parent: 'SpotLight', center_x=0, center_y=0, radius=50.0, color=arcade.color.WHITE, mode='soft', entity_name="SubSpotLight"):
        super().__init__(center_x, center_y, radius, color, mode)
        self.entity_name = entity_name
        self.parent = parent
        self.parent.childs.append(self)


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
    editor_transcription: str = 'SpotLight - сложный конусообразный свет'
    editor_fields: dict[str, callable] = None

    _cache_fields = {
        "start_x", "start_y",
        "end_x", "end_y",
        "start_radius", "end_radius",
        "steps", "color", "mode"
    }

    def __post_init__(self):
        self.childs: list[SubSpotLight] = []
        self._cache: str = ''
        self._changet_steps: bool = False
        self.changet = Signal()
        self._recalculare_cache()
        self.editor_fields = {'entity_name': lambda arg: setattr(self, 'entity_name', arg),
                              'start_x': lambda arg: setattr(self, 'start_x', str_to_float(arg)),
                              'start_y': lambda arg: setattr(self, 'start_y', str_to_float(arg)),
                              'end_x': lambda arg: setattr(self, 'end_x', str_to_float(arg)),
                              'end_y': lambda arg: setattr(self, 'end_y', str_to_float(arg)),
                              'start_radius': lambda arg: setattr(self, 'start_radius', str_to_float(arg)),
                              'end_radius': lambda arg: setattr(self, 'end_radius', str_to_float(arg)),
                              'steps': lambda arg: setattr(self, 'steps', str_to_int(arg)),
                              'color': lambda arg: setattr(self, 'color', str_to_int_tuple(arg)),
                              'mode': lambda arg: setattr(self, 'mode', arg)}
        self.editor_tags = {'color': 'color',
                            'mode': ['soft', 'hard']}

    def _recalculare_cache(self, length: int = 10):
        characters = string.ascii_letters + string.digits
        self._cache = ''.join(random.choices(characters, k=length))
        self.changet.emit()

    def get_cache(self) -> str:
        return self._cache

    def from_json(self, json: dict) -> None:
        self.start_x = json.get("start_x", 0)
        self.start_y = json.get("start_y", 0)
        self.end_x = json["end_x"]
        self.end_y = json["end_y"]
        self.start_radius = json["start_radius"]
        self.end_radius = json["end_radius"]
        self.steps = json.get("steps", 4)
        self.color = json.get("color", arcade.color.WHITE)
        self.mode = json.get("mode", 'soft')

    def to_json(self) -> dict:
        d = {"entity_name": self.entity_name, "start_x": self.start_x,
        "start_y": self.start_y, "end_x": self.end_x, "end_y": self.end_y,
        "start_radius": self.start_radius, "end_radius": self.end_radius,
        "steps": self.steps, "color": self.color, "mode": self.mode}
        return d
    
    def __setattr__(self, name, value):
        old_value = getattr(self, name, None)

        if name == 'steps' and value != old_value:
            self._changet_steps = True

        super().__setattr__(name, value)

        if (name in self._cache_fields and old_value != value and "_cache" in self.__dict__):
            self._recalculare_cache()


class LightLayerCache(LightLayer):
    """Класс реализующий LightLayer, но поддерживающий хеш"""
    def __init__(self, width, height):
        super().__init__(width, height)
        self._cache = ''
        self._recalculare_cache()
        self._queue_for_deletion = []
    
    def add(self, light: CurcleLight | SpotLight):
        super().add(light)
        if isinstance(light, SpotLight):
            light.changet.connect(self._recalculare_cache)
        self._recalculare_cache()

    def remove(self, light):
        super().remove(light)

        if isinstance(light, SpotLight):
            light.changet.disconnect(self._recalculare_cache)
            self._queue_for_deletion.append(light)

        self._recalculare_cache()

    def get_cache(self) -> str:
        return self._cache

    def _recalculare_cache(self, length: int = 10):
        characters = string.ascii_letters + string.digits
        self._cache = ''.join(random.choices(characters, k=length))

    def clear(self):
        super().clear()
        self._queue_for_deletion.clear()
        self._recalculare_cache()


class LightList(list):
    """Список источников света с поддержкой хеша"""
    def __init__(self, scene):
        super().__init__()
        self.changed = Signal()
        self.scene = scene

    def append(self, light: SpotLight | CurcleLight):
        super().append(light)
        light.changet.connect(self.scene.window.buffer_light._recalculare_cache)
        self.scene.window.buffer_light._recalculare_cache()
        self.changed.emit()

    def remove(self, light: SpotLight | CurcleLight):
        super().remove(light)

        light.changet.disconnect(
            self.scene.window.buffer_light._recalculare_cache
        )

        if isinstance(light, SpotLight):
            self.scene.window.buffer_light._queue_for_deletion.append(light)

        self.scene.window.buffer_light._recalculare_cache()
        self.changed.emit()

    def clear(self):
        super().clear()
        self.scene.window.buffer_light._recalculare_cache()
        self.changed.emit()