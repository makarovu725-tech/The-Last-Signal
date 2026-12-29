"""Модуль, отвечающий за игровую логику"""
import arcade
from irclasses.scene import Scene
GRAVITY = 500
JUMP_SPEED = 450
PLAYER_SPEED = 800
ENEMY_SPEED = 180
scene: Scene = None
is_on_ground_for_player = True
is_on_ground_for_enemy = True
velocity_y = 0

def init():
    pass

def update(delta_time):
    #Камера
    scene.camera.position = scene.player.position

    global velocity_y, is_on_ground_for_player, is_on_ground_for_enemy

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


    #Обработка столкновения с врагом, изменение здоровья
    collisions = arcade.check_for_collision_with_list(scene.player, scene.enemys)
    if collisions:
        scene.player.take_damage(0.05)

    # Настройка врага
    for enemy in scene.enemys:
        distance_x = scene.player.center_x - enemy.center_x

        if distance_x > 0:
            enemy.change_x = enemy.speed
        elif distance_x < 0:
            enemy.change_x = -enemy.speed
        else:
            enemy.change_x = 0

        enemy.center_x += enemy.change_x * delta_time

        #Дбавляем гравитацию врагу
        enemy.velocity_y -= GRAVITY * delta_time
        enemy.center_y += enemy.velocity_y * delta_time

        #Обработка столкновения врага
        collisions = arcade.check_for_collision_with_list(enemy, scene.walls)
        if collisions:
            is_on_ground_for_enemy = True
            enemy.velocity_y = 0
            enemy.bottom = collisions[0].top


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