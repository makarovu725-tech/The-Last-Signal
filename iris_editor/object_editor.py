import arcade

obj: arcade.Sprite


def set_name(name: str):
    obj.entity_name = name


def change_x(x: float):
    obj.center_x = x


def change_y(y: float):
    obj.center_y = y


def change_scale(scale: float):
    obj.scale = scale


def change_texture(texture_path: str):
    obj.set_texture(arcade.load_texture(texture_path))


def set_obj(_obj: arcade.Sprite):
    global obj
    obj = _obj