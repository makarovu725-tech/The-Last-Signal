import arcade

obj: arcade.Sprite | None = None


def set_name(_name: str):
    global obj
    if obj:
        obj.entity_name = _name


def change_x(x: float):
    global obj
    if obj:
        obj.center_x = x


def change_y(y: float):
    global obj
    if obj:
        obj.center_y = y


def change_scale_x(scale: float):
    global obj
    if obj:
        obj.scale_x = scale


def change_scale_y(scale: float):
    global obj
    if obj:
        obj.scale_y = scale


def change_texture(texture_path: str):
    global obj
    if obj:
        try:
            obj.texture = arcade.load_texture(texture_path)
        except Exception as e:
            print(f'Во время загрузки текстуры произошла ошибка: {e}')


def change_index(index: int):
    global obj
    if obj:
        obj.z_index = index


def set_obj(_obj: arcade.Sprite):
    print("ObjectEditor;:set_obj;:")
    global obj
    obj = _obj