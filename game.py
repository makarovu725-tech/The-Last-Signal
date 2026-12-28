"""Модуль, заускающий игру"""
from engine import engine as Engine
from irclasses.scene import *
from irclasses.entities import *   

print("Последний сигнал 2026 - все права зищищены")
print("Инициализация движка...")
Engine.init()

# Создаём сцену из json файла
scene = Scene()

scene.from_json("assets/levels/level1.json")
scene.setup()
scene.init()

# Устанавливаем сцену
Engine.set_scene(scene)

print("Старт движка")
Engine.start()
print("Движок окончил свою работу")