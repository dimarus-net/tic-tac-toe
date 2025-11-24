"""
Инициализация настроечных переменных, используемых в игре
"""

separator = "".join(["=" for _ in range(80)])

field_sizes = {
    "1": {"type": "3 x 3", "size": 3},
    "2": {"type": "4 x 4", "size": 4},
    "3": {"type": "5 x 5", "size": 5}
}

chars = {
    "1": "x",
    "2": "o"
}

empty_char = "-"
