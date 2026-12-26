from dataclasses import dataclass
from irclasses.entities import Player
import arcade


@dataclass
class GameScene:
    player: Player
    player_list: arcade.SpriteList
    generator: arcade.SpriteList
    guns: arcade.SpriteList
    bullets: arcade.SpriteList
    enemys: arcade.SpriteList
    walls: arcade.SpriteList
    sprites: arcade.SpriteList
    exits: arcade.SpriteList