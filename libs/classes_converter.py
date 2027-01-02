def str_to_int(string: str) -> int:
    try:
        return int(string)
    except ValueError as e:
        print(f'При конвертировании строки "{string}" в int произошал ошибка: {e}')
        return 0


def str_to_float(string: str) -> float:
    try:
        return float(string)
    except ValueError as e:
        print(f'При конвертировании строки "{string}" в float произошал ошибка: {e}')
        return 0.0


def str_to_int_arr(string: str) -> tuple:
    arr = []
    for symbol in string.split(','):
        if symbol.isdigit():
            arr.append(int(symbol))
    return arr


def str_to_int_tuple(string: str) -> tuple:
    arr = []
    for symbol in string.split(','):
        if symbol.isdigit():
            arr.append(int(symbol))
    return tuple(arr)