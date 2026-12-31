from dataclasses import dataclass
from irclasses.scene import *

import arcade
from arcade.future.light import *


@dataclass(frozen=True)
class RenderData:
    camera: arcade.Camera2D
    render_data: list[IrisObject]
    standart_light: list[Light]
    spot_light: list[Light]
    window: arcade.Window
    atmosphere_color: tuple


class RenderEngine:
    """шаблон движка рендера. Сам по себе бесполезен"""
    def _pre_render(self, game_scene: Scene, window: arcade.Window, atmosphere_color: tuple) -> list[IrisObject]:
        """Подготавляивает данные для рендеринга"""
        print('RenderEngine;:_pre_render;: Подготовленны данные для рендеринга')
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

        return RenderData(game_scene.camera,
                          sorted([element for sublist in scene_objects for element in sublist], key=lambda x: x.z_index),
                          game_scene.lights,
                          game_scene.spot_lights,
                          window,
                          atmosphere_color)

    def render(self, game_scene: Scene, window: arcade.Window, atmosphere_color: tuple) -> None:
        """Выполняет рендеринг"""
        render_data = self._pre_render(game_scene, window, atmosphere_color)
        self._draw(render_data)

    def _draw(self, render_data: RenderData):
        pass

    def _draw_ui(self) -> None:
        """Отрисовывает UI"""
        pass

    def update_caches(self) -> None:
        """Обновляет кеши"""
        pass


class BasicRenderer(RenderEngine):
    """Простой рендер. Отрисовывает то, что в игре"""
    def _draw(self, render_data: RenderData):
        # Готовим окно к отрисовке
        render_data.window.clear()
        render_data.camera.use()

        # Отрисовываем все спрайты в порядке z_index
        for sprite in sorted(render_data.render_data, key=lambda x: x.z_index):
            arcade.draw_sprite(sprite)


class StandardRenderer(RenderEngine):
    """Базовый рендер. Отрисовывает то, что в игре. Поддерживает стандартный свет arcade"""
    def _draw(self, render_data: RenderData):
        # Готовим окно к отрисовке
        render_data.window.clear()
        render_data.camera.use()

        with render_data.window.light_layer:
            # Отрисовываем все спрайты в порядке z_index
            for sprite in sorted(render_data.render_data, key=lambda x: x.z_index):
                arcade.draw_sprite(sprite)
        
        render_data.window.light_layer.draw(ambient_color=render_data.atmosphere_color) # рисуем слой света


class AdvancedRenderer(RenderEngine):
    """Отрисовывает то, что в игре. Поддерживает продвинутые источники света"""
    def _draw(self, render_data: RenderData):
        # Готовим окно к отрисовке
        render_data.window.clear()
        render_data.camera.use()

        buffer = LightLayer(render_data.window.width, render_data.window.height)

        # Собираем свет в буффер ↆↆↆ
        # Обычный свет
        for light in render_data.standart_light:
            buffer.add(light)

        # Кастомный SpotLight
        for spot in render_data.spot_light:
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
            for sprite in sorted(render_data.render_data, key=lambda x: x.z_index):
                arcade.draw_sprite(sprite)
        
        buffer.draw(ambient_color=render_data.atmosphere_color)