from irclasses.scene import Scene
import arcade

from libs.signal import *

dragging_sprite = None
scene: Scene = None

save_signal = Signal()
delete_signal = Signal()
copy_signal = Signal()


def update(delta_time):
    pass


def on_key_press(self, key, modifiers):
    # symbol — нажатая клавиша (значение из arcade.key)
    # modifiers — битовая маска (Shift, Ctrl, Alt и т.п.)
    if key == arcade.key.S and modifiers & arcade.key.MOD_CTRL:
        print('EditorLogic;:on_key_press;: Вызвано сохранение;:')
        save_signal.emit()
    if key == arcade.key.D and modifiers & arcade.key.MOD_CTRL:
        print('EditorLogic;:on_key_press;: Вызвано дублирование;:')
        copy_signal.emit()
    if key == arcade.key.DELETE:
        print('EditorLogic;:on_key_press;: Вызвано удаление;:')
        delete_signal.emit()


def on_key_release(self, key, modifiers):
    # symbol — клавиша, которая была отпущена
    # modifiers — битовая маска (Shift, Ctrl, Alt и т.п.)
    pass


def on_mouse_press(self, x, y, button, modifiers):
    global dragging_sprite
    if button == arcade.MOUSE_BUTTON_LEFT:
        if scene:
            # проверяем попадание по пикселям; hit_box учитывает прозрачность PNG
            hits = []
            hits.append(arcade.get_sprites_at_point((x + scene.camera.position.x, y + scene.camera.position.y), scene.sprites))
            hits.append(arcade.get_sprites_at_point((x + scene.camera.position.x, y + scene.camera.position.y), scene.walls))
            hits.append(arcade.get_sprites_at_point((x + scene.camera.position.x, y + scene.camera.position.y), scene.enemys))
            hits.append(arcade.get_sprites_at_point((x + scene.camera.position.x, y + scene.camera.position.y), scene.guns))
            hits.append(arcade.get_sprites_at_point((x + scene.camera.position.x, y + scene.camera.position.y), scene.generator))
            hits.append(arcade.get_sprites_at_point((x + scene.camera.position.x, y + scene.camera.position.y), scene.player_list))
            hits.append(arcade.get_sprites_at_point((x + scene.camera.position.x, y + scene.camera.position.y), scene.effects))
            arr = list(filter(lambda x: len(x) != 0, hits))
            if arr:
                dragging_sprite = arr[-1][-1]


def on_mouse_drag(self, x, y, dx, dy, buttons, modifiers):
    global dragging_sprite
    if dragging_sprite:
        dragging_sprite.center_x += dx
        dragging_sprite.center_y += dy
    if buttons == arcade.MOUSE_BUTTON_MIDDLE:
        scene.camera.position = arcade.Vec2(scene.camera.position.x - dx, scene.camera.position.y - dy)


def on_mouse_release(self, x, y, button, modifiers):
    global dragging_sprite
    if dragging_sprite:
        dragging_sprite = None


def set_scene(_scene: Scene):
    global scene
    scene = _scene