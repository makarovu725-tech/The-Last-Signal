from dataclasses import dataclass
from irclasses.scene import *
from irclasses.light import *
from libs.arcade_cache_list import *

import arcade
from arcade.future.light import *


@dataclass(frozen=True)
class RenderData:
    camera: arcade.Camera2D
    render_data: arcade.SpriteList
    standart_light: list[Light]
    spot_light: list[SpotLight]
    window: arcade.Window
    atmosphere_color: tuple


class RenderEngine:
    """шаблон движка рендера. Сам по себе бесполезен"""
    def __init__(self):
        self.cache = {}
        self.render_data = None
            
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
        buffer = []

        for sprite_list in scene_objects:
            for sprite in sprite_list:
                buffer.append(sprite)

        for sprite in sorted(buffer):
            draw_arr.append(sprite)

        self.render_data = RenderData(game_scene.camera,
                                      draw_arr,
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

        # Отрисовываем все спрайты
        self.render_data.render_data.draw()


class StandardRenderer(RenderEngine):
    """Базовый рендер. Отрисовывает то, что в игре. Поддерживает стандартный свет arcade"""
    def _draw(self):
        # Готовим окно к отрисовке
        self.render_data.window.clear()
        self.render_data.camera.use()

        with self.render_data.window.light_layer:
           # Отрисовываем все спрайты
           self.render_data.render_data.draw()
        # рисуем слой света
        self.render_data.window.light_layer.draw(ambient_color=self.render_data.atmosphere_color)


class AdvancedRenderer(RenderEngine):
    """Отрисовывает то, что в игре. Поддерживает продвинутые источники света"""
    def _draw(self):
        # Готовим окно к отрисовке
        self.render_data.window.clear()
        self.render_data.camera.use()

        # Собираем сложный свет в буффер ↆↆↆ
        obj_id = id(self.render_data.window.buffer_light)
        # Проверяем нужно ли переасчитывать освещение
        if obj_id not in self.cache or self.render_data.window.buffer_light.get_cache() != self.cache[obj_id]:
            print("AdvancedRenderer;:_draw;:Перерасчитан свет;:")

            # Удаляем из сцены старые закешированные остатки
            if self.render_data.window.buffer_light._queue_for_deletion:
                for deleted_light in self.render_data.window.buffer_light._queue_for_deletion:
                    for sub_spot in deleted_light.childs:
                        self.render_data.window.buffer_light.remove(sub_spot)
                self.render_data.window.buffer_light._queue_for_deletion.clear()
            
            # Кастомный SpotLight
            for spot in self.render_data.spot_light:

                # Был ли изменён spot - если да то перерасчитываем
                if id(spot) not in self.cache or spot.get_cache() != self.cache[id(spot)]:

                    # Если у spot было изменено количество шагов - полный перерасчёт, иначе - редактирвоание уже созданных SubSpotLight
                    if not spot.childs or spot._changet_steps:
                        print(f"AdvancedRenderer;:_draw;:for spot in self.render_data.spot_light;:Перерасчитан SpotLight({spot.entity_name});:")

                        # очищаем старые SubSpotLight
                        for sub_spot in spot.childs:
                            self.render_data.window.buffer_light.remove(sub_spot)
                        spot.childs.clear()

                        # Создаём новые SubSpotLight
                        for i in range(spot.steps):
                            t = i / max(spot.steps - 1, 1)

                            x = spot.start_x + (spot.end_x - spot.start_x) * t
                            y = spot.start_y + (spot.end_y - spot.start_y) * t
                            radius = (
                                spot.start_radius
                                + (spot.end_radius - spot.start_radius) * t
                            )

                            self.render_data.window.buffer_light.add(
                                SubSpotLight(spot, x, y, radius, spot.color, spot.mode)
                            )
                        
                        spot._changet_steps = False
                    
                    else: # Редактированеи уже существующих sub-spot-light
                        print(f"AdvancedRenderer;:_draw;:for spot in self.render_data.spot_light;:Отредактированы уже существующие SubSpotLight({spot.entity_name});:")
                        for i in range(spot.steps):
                            t = i / max(spot.steps - 1, 1)

                            x = spot.start_x + (spot.end_x - spot.start_x) * t
                            y = spot.start_y + (spot.end_y - spot.start_y) * t

                            radius = (
                                spot.start_radius
                                + (spot.end_radius - spot.start_radius) * t
                            )

                            sub_spot = spot.childs[i]

                            sub_spot.position = (x, y)
                            sub_spot.radius = radius
                            sub_spot._color = spot.color[:3]
                            sub_spot._attenuation = (
                                Light.HARD if spot.mode == 'hard' else Light.SOFT
                            )

                        self.render_data.window.buffer_light._rebuild = True
                    self.cache[id(spot)] = spot.get_cache()
            
            self.cache[obj_id] = self.render_data.window.buffer_light.get_cache()

        # Отрисовываем собраный свет
        with self.render_data.window.buffer_light:
            target = self.render_data.window.ctx.active_framebuffer

            with self.render_data.window.light_layer:
                self.render_data.render_data.draw()

            self.render_data.window.light_layer.draw(
                target=target,
                ambient_color=(255, 255, 255)
            )

        # Применяем сложное освещение
        self.render_data.window.buffer_light.draw(
            ambient_color=self.render_data.atmosphere_color
        )