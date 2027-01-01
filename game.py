"""Модуль, заускающий игру"""
from engine import engine as Engine
import arcade
from irclasses.light import SpotLight

print("Последний сигнал 2026 - все права зищищены")
print("Инициализация движка...")
Engine.init()

print("Старт движка")
Engine.start()
print("Движок окончил свою работу")