"""
Основная логика игры
"""

import random
import time

from game_settings import separator, field_sizes, chars, empty_char
from game_functions import field_get, field_render, field_place_char, field_get_char, lines_get, line_group_by_state
from game_exceptions import NegativeCoordinates, PlaceOccupied

wanna_play = True

while wanna_play:

    print("\nИГРА КРЕСТИКИ-НОЛИКИ")
    print(separator)

    print("Выберите размер поля")
    for key, value in field_sizes.items():
        print(f"{key}. {value['type']}")
    player_choice = ""
    while True:
        player_choice = input("Введите номер: ")
        if player_choice in field_sizes:
            field_size = field_sizes[player_choice]["size"]
            break
        print("Ошибка! Неверный выбор!")
    print(separator)

    print("Выберите символ для своих ходов (крестик ходит первым)")
    for key, value in chars.items():
        print(f"{key}. {value}")
    player_choice = ""
    while True:
        player_choice = input("Введите номер: ")
        if player_choice in chars:
            player_char = chars[player_choice]
            computer_char = chars[str(3 - int(player_choice))]
            player_move = int(player_choice) == 1
            break
        print("Ошибка! Неверный выбор!")
    print(separator)

    game_field = field_get(fld_size=field_size, empty_chr=empty_char)
    lines = lines_get(fld_size=field_size)

    moves_count = 0
    max_moves_count = field_size ** 2
    winner = "компьютер"
    game_over = False
    game_draw = False
    while True:
        field_render(game_field)
        if game_over:
            message = "Игра окончена, победил"
            if game_draw:
                message += "а дружба :-)"
            else:
                message += f" {winner}"
            print(message)
            break
        if player_move:
            while True:
                print("Ваш ход, введите координаты (строка, столбец)...")
                try:
                    place_for_move = (
                        int(input("Номер строки: ")),
                        int(input("Номер столбца: "))
                    )
                    if place_for_move[0] < 0 or place_for_move[1] < 0:
                        raise NegativeCoordinates
                    elif field_get_char(fld=game_field, coord=place_for_move) != empty_char:
                        raise PlaceOccupied
                    field_place_char(fld=game_field, coord=place_for_move, char=player_char)
                    break
                except (ValueError, IndexError, NegativeCoordinates):
                    print("Ошибка! Некорректные координаты, попробуйте повторно")
                except PlaceOccupied:
                    print("Ошибка! Место занято, попробуйте повторно")
            # Проверяем, не выиграл ли игрок:
            for line in lines:
                grouped_line = line_group_by_state(fld=game_field, ln=line)
                player_chars_count = len(grouped_line.get(player_char)) if grouped_line.get(player_char) else 0
                if player_chars_count == field_size:
                    game_over = True
                    winner = "игрок"
                    break
            player_move = False
        else:
            print("Ход компьютера, ожидайте...")
            time.sleep(3)
            player_can_win = False
            line_for_move = None
            line_for_game_draw_move = None
            max_computer_chars_count = -1
            random.shuffle(lines)
            for line in lines:
                grouped_line = line_group_by_state(fld=game_field, ln=line)
                computer_chars_count = len(grouped_line.get(computer_char)) if grouped_line.get(computer_char) else 0
                player_chars_count = len(grouped_line.get(player_char)) if grouped_line.get(player_char) else 0
                empty_chars_count = field_size - computer_chars_count - player_chars_count
                # Проверяем, не может ли здесь выиграть компьютер и если да, то выбираем эту линию для выигрышного хода:
                if computer_chars_count == field_size - 1 and empty_chars_count == 1:
                    line_for_move = grouped_line
                    game_over = True
                    break
                # Проверяем, не может ли здесь выиграть игрок и если да, то выбираем эту линию для блокирующего хода:
                elif player_chars_count == field_size - 1 and empty_chars_count == 1:
                    line_for_move = grouped_line
                    player_can_win = True
                # Выбираем линию для обычного хода (в т.ч., если очевидна ничья):
                elif empty_chars_count and not player_can_win:
                    if not player_chars_count:
                        if computer_chars_count > max_computer_chars_count:
                            line_for_move = grouped_line
                            max_computer_chars_count = computer_chars_count
                    else:
                        line_for_game_draw_move = grouped_line
            # Делаем ход
            line_for_move = line_for_move if line_for_move else line_for_game_draw_move
            place_for_move = random.choice(line_for_move[empty_char])
            field_place_char(fld=game_field, coord=place_for_move, char=computer_char)
            player_move = True
            print("Номер строки:", place_for_move[0])
            time.sleep(1)
            print("Номер столбца:", place_for_move[1])
            time.sleep(1)
        moves_count += 1
        if moves_count == max_moves_count:
            game_over = True
            game_draw = True
        print(separator)
    if winner == "компьютер":
        print("Удачи в следующей игре!")
    else:
        print("Поздравляем с победой!")
    print(separator)

    print("Играем еще раз?")
    while True:
        player_choice = input("Введите ответ (д/н): ")
        if player_choice.lower() == "д":
            print(separator)
            break
        elif player_choice.lower() == "н":
            wanna_play = False
            break
        else:
            print("Ошибка! Некорректный ответ!")
