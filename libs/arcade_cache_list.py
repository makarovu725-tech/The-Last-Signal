import arcade
import random
import string
from libs.signal import *


class SpriteListCache(arcade.SpriteList):
    cache_changet = Signal()
    def __init__(self, use_spatial_hash = False, spatial_hash_cell_size = 128, atlas = None, capacity = 100, lazy = False, visible = True):
        super().__init__(use_spatial_hash, spatial_hash_cell_size, atlas, capacity, lazy, visible)
        self._cache: str = ''
        self._udpate_cache()
        self.cache_changet = Signal()

    def _udpate_cache(self, length: int = 10) -> str:
        characters = string.ascii_letters + string.digits
        self._cache = ''.join(random.choices(characters, k=length))
        self.cache_changet.emit()

    def get_cache(self):
        return self._cache

    def append(self, sprite: arcade.Sprite):
        super().append(sprite)
        sprite.changet.connect(self._udpate_cache)
        self._udpate_cache()

    def remove(self, sprite: arcade.Sprite):
        super().remove(sprite)
        sprite.changet.disconnect(self._udpate_cache)
        self._udpate_cache()
        
    def clear(self):
        super().clear()
        for sprite in super():
            sprite.changet.disconnect(self._udpate_cache)
        self._udpate_cache()