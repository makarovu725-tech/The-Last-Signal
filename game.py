"""Модуль, заускающий игру"""
from engine import engine as Engine
import arcade
from irclasses.light import SpotLight

print("Последний сигнал 2026 - все права зищищены")
print("Инициализация движка...")
Engine.init()


light: SpotLight = None


def add_light(any):
    global light
    print("add_light")
    light = SpotLight(1000, 1080, 1000, 0, 100, 500, 5)
    light.entity_name = 'TestLight'
    Engine.scene.spot_lights.append(light)


def update_light(any):
    global light
    print("update_light")
    light.start_x = 2000
    light.end_x = 2000
    light.color = arcade.color.RED


def delete_light(any):
    global light
    print("delete_light")
    Engine.scene.spot_lights.remove(light)


arcade.schedule_once(add_light, 5)
arcade.schedule_once(update_light, 10)
arcade.schedule_once(delete_light, 15)

print("Старт движка")
Engine.start()
print("Движок окончил свою работу")