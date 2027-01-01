"""Модуль, заускающий игру"""
from engine import engine as Engine
import arcade
from irclasses.light import SpotLight

print("Последний сигнал 2026 - все права зищищены")
print("Инициализация движка...")
Engine.init()

def abo(any=None):
    Engine.scene.spot_lights.append(SpotLight(1200, 1080, 1200, 0, 100, 500, 4))
    print('add------------------------------------------------------------------------')

print("Старт движка")
arcade.schedule_once(abo, 20)
Engine.start()
print("Движок окончил свою работу")