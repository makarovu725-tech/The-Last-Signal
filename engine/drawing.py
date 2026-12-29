import arcade
from irclasses.scene import *
from libs.signal import *

WINDOW = None
WIDTH = 1920
HEIGHT = 1080
UI_CAMERA = None
scene: Scene = None
closed = Signal()


class GameView(arcade.Window):
    def __init__(self, update_def, key_press_def, key_release_def,
                 mouse_press_def, mouse_drag_def,mouse_release_def,
                 width = 1920, height = 1080, title = "The Last Signal",
                 resizeble=False, fullscreen=True, vsync=True):
        super().__init__(width, height, title, fullscreen, resizeble, vsync=vsync)
        self.update_def = update_def
        self.key_press_def = key_press_def
        self.key_release_def = key_release_def
        self.mouse_press_def = mouse_press_def
        self.mouse_drag_def = mouse_drag_def
        self.mouse_release_def = mouse_release_def

    def on_draw(self):
        if scene:
            draw(scene, self)

    def on_update(self, delta_time):
        if self.update_def:
            self.update_def(delta_time)

    def on_mouse_press(self, x, y, button, modifiers):
        if self.mouse_press_def:
            self.mouse_press_def(self, x, y, button, modifiers)

    def on_mouse_drag(self, x, y, dx, dy, buttons, modifiers):
        if self.mouse_drag_def:
            self.mouse_drag_def(self, x, y, dx, dy, buttons, modifiers)

    def on_mouse_release(self, x, y, button, modifiers):
        if self.mouse_release_def:
            self.mouse_release_def(self, x, y, button, modifiers)

    def on_key_press(self, symbol, modifiers):
        if self.key_press_def:
            self.key_press_def(self, symbol, modifiers)

    def on_key_release(self, symbol, modifiers):
        if self.key_release_def:
            self.key_release_def(self, symbol, modifiers)

    def refresh(self):
        if scene:
            self.on_draw()
            self.flip()

    def on_close(self):
        closed.emit()
        super().on_close()

    def on_resize(self, width, height):
        super().on_resize(width, height)

        if width <= 0 or height <= 0:
            return

        if scene is None or scene.camera is None:
            return

        scene.camera.viewport = arcade.LBWH(
            0, 0, width, height
        )


def init(update_def, key_press_def, key_release_def, mouse_press_def,
         mouse_drag_def, mouse_release_def, width = 1920, height = 1080,
         title = "The Last Signal", resizeble=False, fullscreen=True, vsync=True):
    """Инициализирует модуль отрисовки"""
    global WINDOW
    global WIDTH
    global HEIGHT
    global UI_CAMERA

    WINDOW = GameView(update_def, key_press_def, key_release_def, mouse_press_def,
                      mouse_drag_def, mouse_release_def, width, height, title, resizeble,
                      fullscreen, vsync)
    WIDTH = width
    HEIGHT = height
    UI_CAMERA = arcade.Camera2D()


def draw(game_scene: Scene, window: GameView):
    """Отрисовывает то, что в игре"""
    window.clear()
    scene.camera.use()
    game_scene.sprites.draw()
    game_scene.walls.draw()
    game_scene.generator.draw()
    game_scene.guns.draw()
    game_scene.exits.draw()
    game_scene.enemys.draw()
    game_scene.player_list.draw()
    game_scene.bullets.draw()
    game_scene.effects.draw()


def update():
    WINDOW.refresh()


def set_scene(_scene: Scene):
    print(f'Drawing;:set_scene;: Установлена сцена;;')
    global scene
    scene = _scene