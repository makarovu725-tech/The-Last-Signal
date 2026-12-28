"""Модуль, заускающий игру"""
from engine import engine as Engine
from irclasses.scene import *
from irclasses.entities import *   

print("Последний сигнал 2026 - все права зищищены")
print("Инициализация движка...")
Engine.init()

# Создаём сцену из json файла
scene = Scene()

# Устанавливаем сцену
Engine.set_scene(scene)

print("Старт движка")
Engine.start()
print("Движок окончил свою работу")