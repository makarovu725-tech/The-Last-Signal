import arcade

obj: arcade.Sprite


def set_name(_name: str):
    global obj
    if obj:
        print('object editor in def "set_name"')
        print('obj.entity_name;; ', obj.entity_name)
        print('_name;;', _name)
        obj.entity_name = _name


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