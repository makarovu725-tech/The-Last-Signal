"""Я решил сложить все эти классы в один скрипт, потому что так удобнее"""
import arcade
import math


class Entity(arcade.Sprite):
    def __init__(self, path_or_texture = 'assets/images/no_texture.png', scale = 1, center_x = 0, center_y = 0, angle = 0, entity_name='Entity', **kwargs):
        super().__init__(path_or_texture, scale, center_x, center_y, angle, **kwargs)
        self.entity_name = entity_name
        self.z_index = 0


class Player(Entity):
    def __init__(self, path_or_texture = 'assets/images/no_texture.png', scale=1, center_x=0, center_y=0, angle=0, entity_name='Entity', health = 100, max_health = 100, **kwargs):
        super().__init__(path_or_texture, scale, center_x, center_y, angle, entity_name, **kwargs)
        self.health = health
        self.max_health = max_health

    def take_damage(self, damage):
        self.health = max(0, self.health - damage)
        print(f'Враг аттакует, текущее здоровье:{self.health}')


class Enemy(Entity):
    def __init__(self, path_or_texture = 'assets/images/no_texture.png', scale=1, center_x=0, center_y=0, angle=0, entity_name='Entity', speed=180, **kwargs):
        super().__init__(path_or_texture, scale, center_x, center_y, angle, entity_name, **kwargs)

        # Передвижение и физика
        self.speed = speed
        self.velocity_y = 0
        self.is_on_ground = True

        # Характеристики обнаружения и атаки
        self.detection_range = 600
        self.attack_range = 50
        self.damage = 10

        # Перезарядка атаки
        self.attack_cooldown = 1.0
        self.attack_timer = 0

        # Состояние AI
        self.state = "idle"

class Bullet(Entity):
    def __init__(self, path_or_texture = None, scale = 1, center_x = 0, center_y = 0, angle = 0, speed = 1000,
                  damage = 30, owner = None, lifetime = 5.0, **kwargs):
        super().__init__(path_or_texture, scale, center_x, center_y, angle, **kwargs)
        self.speed = speed
        self.damage = damage
        self.owner = owner
        self.lifetime = lifetime
        self.velocity_x = 0
        self.velocity_y = 0

    #Задаёт пуле направление полёта.
    def set_direction(self, target_x, target_y):
        dx = target_x - self.center_x
        dy = target_y - self.center_y
        distance = math.hypot(dx, dy)
        #Проверяем что не ноль и нормализуем скорость
        if distance != 0:
            direction_x = dx / distance
            direction_y = dy / distance

            #Получаем текущую скорость
            self.velocity_x = direction_x * self.speed
            self.velocity_y = direction_y * self.speed
        