import arcade
from irclasses.scene import *

WINDOW = None
scene: Scene = None


class GameView(arcade.Window):
    def __init__(self, update_def, key_press_def, key_release_def, width = 1280, height = 720, title = "The Last"):
        super().__init__(width, height, title)
        self.update_def = update_def
        self.key_press_def = key_press_def
        self.key_release_def = key_release_def

    def on_draw(self):
        draw(scene, self)

    def on_update(self, delta_time):
        self.update_def(delta_time)

    def on_key_press(self, symbol, modifiers):
        self.key_press_def(self, symbol, modifiers)

    def on_key_release(self, symbol, modifiers):
        self.key_release_def(self, symbol, modifiers)


def init(update_def, key_press_def, key_release_def, width = 1920, height = 1080, title = "The Last"):
    """Инициализирует модуль отрисовки"""
    global WINDOW
    WINDOW = GameView(update_def, key_press_def, key_release_def, width, height, title)


def draw(_scene: Scene, window: GameView):
    """Отрисовывает то, что в игре"""
    window.clear()
    if scene:
        _scene.sprites.draw()
        _scene.walls.draw()
        _scene.generator.draw()
        _scene.guns.draw()
        _scene.exits.draw()
        _scene.bullets.draw()
        _scene.enemys.draw()
        _scene.player_list.draw()
        _scene.effects.draw()


def set_scene(_scene: Scene):
    global scene
    scene = _scene