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