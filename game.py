"""Модуль, заускающий игру"""
from modules import engine as Engine
from irclasses.scene import *
from irclasses.entities import *

print("Последний сигнал 2026 - все права зищищены")
print("Инициализация движка...")
Engine.init()

# Создаём игрока и сцену
player = Player(":resources:images/animated_characters/male_person/malePerson_idle.png", 1, 100, 100)
player_list = arcade.SpriteList()
player_list.append(player)

scene = Scene(player, player_list, arcade.SpriteList(), arcade.SpriteList(), arcade.SpriteList(),
              arcade.SpriteList(), arcade.SpriteList(), arcade.SpriteList(), arcade.SpriteList())

# Устанавливаем сцену
Engine.set_scene(scene)

print("Старт движка")
Engine.start()
print("Движок окончил свою работу")