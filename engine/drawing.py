import arcade
from arcade.future.light import Light, LightLayer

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
                 resizeble=False, fullscreen=True, vsync=True, future_lighting: bool = True):
        super().__init__(width, height, title, fullscreen, resizeble, vsync=vsync)
        self.light_layer = LightLayer(self.width, self.height)
        self.dynamic_light_layer = LightLayer(self.width, self.height)
        self.update_def = update_def
        self.key_press_def = key_press_def
        self.key_release_def = key_release_def
        self.mouse_press_def = mouse_press_def
        self.mouse_drag_def = mouse_drag_def
        self.mouse_release_def = mouse_release_def
        self.future_lighting = future_lighting

    def setup(self, _scene: Scene):
        self.light_layer.clear()
        self.dynamic_light_layer.clear()

        for light in _scene.lights:
            print('312')
            self.light_layer.add(light)

        for dynamic_light in _scene.spot_lights:
            self.dynamic_light_layer.add(dynamic_light)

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

        self.light_layer.resize(width, height)
        self.dynamic_light_layer.resize(width, height)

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
    # Создаём список списков со всеми обьектами сцены
    scene_objects = [
        game_scene.sprites,
        game_scene.walls,
        game_scene.generator,
        game_scene.guns,
        game_scene.exits,
        game_scene.enemys,
        game_scene.player_list,
        game_scene.bullets,
        game_scene.effects
    ]

    # Превращаем список списков в один список со спрайтами
    draw_list = [element for sublist in scene_objects for element in sublist]

    # Гтовим окно к отрисовке
    window.clear()
    scene.camera.use()

    if window.future_lighting: # Если установлено красивое освещение, то отрисовываем с красивым освещением
        with window.light_layer:
            # Отрисовываем все спрайты в порядке z_index
            for sprite in sorted(draw_list, key=lambda x: x.z_index):
                arcade.draw_sprite(sprite)
        window.light_layer.draw()
    else: # иначе просто отрисовываем спрайты как обычно
        # Отрисовываем все спрайты в порядке z_index
        for sprite in sorted(draw_list, key=lambda x: x.z_index):
            arcade.draw_sprite(sprite)


def update():
    WINDOW.refresh()


def set_scene(_scene: Scene):
    print(f'Drawing;:set_scene;: Установлена сцена;;')
    global scene
    scene = _scene
    WINDOW.setup(_scene)