"""Модуль, отвечающий за игровую логику"""
import arcade
from irclasses.scene import Scene
import math
GRAVITY = 500
JUMP_SPEED = 450
PLAYER_SPEED = 800
ENEMY_SPEED = 180
scene: Scene = None
is_on_ground_for_player = True
velocity_y = 0


def init():
    pass


def update(delta_time):
    global velocity_y, is_on_ground_for_player

    scene.player.center_x += scene.player.change_x * delta_time
    velocity_y -= GRAVITY * delta_time
    scene.player.center_y += velocity_y * delta_time

    #Обработка столкновения игрока
    collisions = arcade.check_for_collision_with_list(scene.player, scene.walls)
    if collisions:
        is_on_ground_for_player = True
        velocity_y = 0
        scene.player.bottom = collisions[0].top
    else:
        is_on_ground_for_player = False

    # Настройка врага
    for enemy in scene.enemys:
        # Расстояние между игроком и врагом
        distance_x = scene.player.center_x - enemy.center_x
        distance_y = scene.player.center_y - enemy.center_y

        distance = math.hypot(distance_x, distance_y)

        # Определяем состояние врага
        if distance > enemy.detection_range:
            enemy.state = "idle"
        elif distance <= enemy.attack_range:
            enemy.state = "attacking"
        else:
            enemy.state = "chasing"

        # Поведение врага
        if enemy.state == "idle":
            enemy.change_x = 0

        elif enemy.state == "chasing":
            if distance_x > 0:
                enemy.change_x = enemy.speed
            elif distance_x < 0:
                enemy.change_x = -enemy.speed
            else:
                enemy.change_x = 0

        elif enemy.state == "attacking":
            enemy.change_x = 0

            enemy.attack_timer -= delta_time

            if enemy.attack_timer <= 0:
                scene.player.take_damage(enemy.damage)
                enemy.attack_timer = enemy.attack_cooldown

        # Горизонтальное движение
        enemy.center_x += enemy.change_x * delta_time

        # Сохраняем нижнюю границу врага до движения
        previous_bottom = enemy.bottom

        # Гравитация
        enemy.velocity_y -= GRAVITY * delta_time
        enemy.center_y += enemy.velocity_y * delta_time

        # По умолчанию считаем, что враг находится в воздухе
        enemy.is_on_ground = False

        # Проверяем приземление на платформы
        for wall in scene.walls:
            if (
                enemy.velocity_y < 0
                and previous_bottom >= wall.top
                and enemy.bottom <= wall.top
                and enemy.right > wall.left
                and enemy.left < wall.right
            ):
                enemy.bottom = wall.top
                enemy.velocity_y = 0
                enemy.is_on_ground = True
                break

    # Камера
    scene.camera.position = scene.player.position


def on_key_press(self, key, modifiers):
    global is_on_ground_for_player, velocity_y
    # symbol — нажатая клавиша (значение из arcade.key)
    # modifiers — битовая маска (Shift, Ctrl, Alt и т.п.)
    if key == arcade.key.D:
        scene.player.change_x = PLAYER_SPEED
    elif key == arcade.key.A:
        scene.player.change_x = -PLAYER_SPEED
    if key == arcade.key.SPACE and is_on_ground_for_player:
        velocity_y = JUMP_SPEED
        is_on_ground_for_player = False


def on_key_release(self, key, modifiers):
    # symbol — клавиша, которая была отпущена
    # modifiers — битовая маска (Shift, Ctrl, Alt и т.п.)
    if key in (arcade.key.D, arcade.key.A):
        scene.player.change_x = 0
    elif key in (arcade.key.W, arcade.key.S):
        scene.player.change_y = 0


def on_mouse_press(self, x, y, button, modifiers):
    pass


def on_mouse_drag(self, x, y, dx, dy, buttons, modifiers):
    pass


def on_mouse_release(self, x, y, button, modifiers):
    pass


def set_scene(_scene: Scene):
    global scene
    scene = _scene