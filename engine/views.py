import arcade

from irclasses.scene import *
from libs.signal import *

from arcade.future.light import Light, LightLayer

from engine.draw_engines import *


class GameView(arcade.Window):
    def __init__(self, engine: RenderEngine, closed_signal: Signal, update_def, key_press_def,
                 key_release_def, mouse_press_def, mouse_drag_def,
                 mouse_release_def, width = 1920, height = 1080,
                 title = "The Last Signal", resizeble=False,
                 fullscreen=True, vsync=True, atmosphere_color=(64, 64, 64)):
        super().__init__(width, height, title, fullscreen, resizeble, vsync=False, draw_rate=1/1000, update_rate=1/1000)
        self.light_layer = LightLayer(self.width, self.height)
        self.buffer_light = LightLayerCache(self.width, self.height)
        self.engine = engine
        self.update_def = update_def
        self.key_press_def = key_press_def
        self.key_release_def = key_release_def
        self.mouse_press_def = mouse_press_def
        self.mouse_drag_def = mouse_drag_def
        self.mouse_release_def = mouse_release_def
        self.atmosphere_color = tuple(atmosphere_color)
        self.closed_signal = closed_signal
        self.scene = None

    def setup(self, _scene: Scene):
        self.light_layer.clear()
        self.buffer_light.clear()

        if self.scene:
            for spot in self.scene.spot_lights:
                spot.changet.disconnect(self.buffer_light._recalculare_cache)
                self.scene.spot_lights.changed.disconnect(self.buffer_light._recalculare_cache)

        for spot in _scene.spot_lights:
            spot.changet.connect(
                self.buffer_light._recalculare_cache
            )

        _scene.spot_lights.changed.connect(
            self.buffer_light._recalculare_cache
        )

        self.scene = _scene

    def on_draw(self):
        # print(f"game fps: {arcade.get_fps()};:")
        if self.scene:
            self.engine.render(self.scene, self, self.atmosphere_color)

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
        if self.scene:
            self.on_draw()
            self.flip()

    def on_close(self):
        self.closed_signal.emit()
        super().on_close()

    def on_resize(self, width, height):
        super().on_resize(width, height)

        if width <= 0 or height <= 0:
            return

        if self.scene is None or self.scene.camera is None:
            return

        self.light_layer.resize(width, height)
        self.buffer_light.resize(width, height)

        self.scene.camera.viewport = arcade.LBWH(
            0, 0, width, height
        )