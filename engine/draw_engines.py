from dataclasses import dataclass
from irclasses.scene import *
from libs.arcade_cache_list import *

import arcade
from arcade.future.light import *


@dataclass(frozen=True)
class RenderData:
    camera: arcade.Camera2D
    render_data: arcade.SpriteList
    standart_light: list[Light]
    spot_light: list[Light]
    window: arcade.Window
    atmosphere_color: tuple


class RenderEngine:
    """шаблон движка рендера. Сам по себе бесполезен"""
    render_data = None
    cache = {}
            
    def _prepare_render_data(self, game_scene: Scene, window: arcade.Window, atmosphere_color: tuple) -> list[IrisObject]:
        print("RenderEngine:;_prepare_render_data;: Подготовлены данные для отрисовки;;")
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

        draw_arr = arcade.SpriteList()

        for sprite_list in scene_objects:
            for sprite in sprite_list:
                draw_arr.append(sprite)

        self.render_data = RenderData(game_scene.camera,
                                      sorted(draw_arr),
                                      game_scene.lights,
                                      game_scene.spot_lights,
                                      window,
                                      atmosphere_color)

    def render(self, game_scene: Scene, window: arcade.Window, atmosphere_color: tuple) -> None:
        """Выполняет рендеринг"""
        if game_scene.get_cache() != self.cache.get('scene', ''):
            self._prepare_render_data(game_scene, window, atmosphere_color)
            self.cache['scene'] = game_scene.get_cache()
        self._draw()

    def _draw(self):
        pass

    def _draw_ui(self) -> None:
        """Отрисовывает UI"""
        pass

    def update_caches(self) -> None:
        """Обновляет кеши"""
        pass


class BasicRenderer(RenderEngine):
    """Простой рендер. Отрисовывает то, что в игре"""
    def _draw(self):
        # Готовим окно к отрисовке
        self.render_data.window.clear()
        self.render_data.camera.use()

        # Отрисовываем все спрайты в порядке z_index
        self.render_data.render_data.draw()


class StandardRenderer(RenderEngine):
    """Базовый рендер. Отрисовывает то, что в игре. Поддерживает стандартный свет arcade"""
    def _draw(self):
        # Готовим окно к отрисовке
        self.render_data.window.clear()
        self.render_data.camera.use()

        with self.render_data.window.light_layer:
            # Отрисовываем все спрайты в порядке z_index
            for sprite in sorted(self.render_data.render_data, key=lambda x: x.z_index):
                arcade.draw_sprite(sprite)
        
        self.render_data.window.light_layer.draw(ambient_color=self.render_data.atmosphere_color) # рисуем слой света


class AdvancedRenderer(RenderEngine):
    """Отрисовывает то, что в игре. Поддерживает продвинутые источники света"""
    def _draw(self):
        # Готовим окно к отрисовке
        self.render_data.window.clear()
        self.render_data.camera.use()

        buffer = LightLayer(self.render_data.window.width, self.render_data.window.height)

        # Собираем свет в буффер ↆↆↆ
        # Обычный свет
        for light in self.render_data.standart_light:
            buffer.add(light)

        # Кастомный SpotLight
        for spot in self.render_data.spot_light:
            for i in range(spot.steps):
                t = i / max(spot.steps - 1, 1)

                x = spot.start_x + (spot.end_x - spot.start_x) * t
                y = spot.start_y + (spot.end_y - spot.start_y) * t
                radius = (
                    spot.start_radius
                    + (spot.end_radius - spot.start_radius) * t
                )

                buffer.add(
                    Light(x, y, radius, spot.color, spot.mode)
                )

        with buffer:
            # Отрисовываем все спрайты в порядке z_index
            for sprite in sorted(self.render_data.render_data, key=lambda x: x.z_index):
                arcade.draw_sprite(sprite)
        
        buffer.draw(ambient_color=self.render_data.atmosphere_color)