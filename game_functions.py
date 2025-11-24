"""
Функции, используемые в игре
"""

def field_get(fld_size: int, empty_chr: str) -> list[list[str]]:
    """
    Формирует и возвращает игровое поле заданного размера,
    проинициализированное заданными символами пустоты
    """
    return [[empty_chr for _ in range(fld_size)] for _ in range(fld_size)]

def field_render(fld: list[list[str]]) -> None:
    """
    Печатает в консоль заданное игровое поле
    """
    print(" ", *range(len(fld)))
    for row in enumerate(fld):
        print(row[0], *row[1])

def field_place_char(fld: list[list[str]], coord: tuple[int, int], char: str) -> None:
    """
    Помещает на заданное игровое поле
    заданный символ по заданным координатам (строка, столбец)
    """
    fld[coord[0]][coord[1]] = char

def field_get_char(fld: list[list[str]], coord: tuple[int, int]) -> str:
    """
    Возвращает символ с заданными координатами (строка, столбец)
    с заданного игрового поля
    """
    return fld[coord[0]][coord[1]]

def lines_get(fld_size: int) -> list[list[tuple[int, int]]]:
    """
    Собирает с заданного игрового поля и возвращает все линии (списки координат):
    горизонтальные, вертикальные и диагонали
    """
    lns, d1, d2 = [], [], []
    for i in range(fld_size):
        lns.append([(i, j) for j in range(fld_size)])
        lns.append([(j, i) for j in range(fld_size)])
        d1.append((i, i))
        d2.append((i, abs(i - fld_size + 1)))
    lns.append(d1)
    lns.append(d2)
    return lns

def line_group_by_state(fld: list[list[str]], ln: list[tuple[int, int]]) -> dict[str, list[tuple[int, int]]]:
    """
    Группирует заданную в виде списка координат линию,
    в зависимости от ее текущего состояния на заданном игровом поле,
    и возвращает словарь, где ключом является символ с игрового поля,
    а значением - список координат линии, в которых находится данный символ
    """
    grouped_ln = {}
    for i in ln:
        ch = field_get_char(fld=fld, coord=i)
        if ch in grouped_ln:
            grouped_ln[ch].append(i)
        else:
            grouped_ln[ch] = [i]
    return grouped_ln
