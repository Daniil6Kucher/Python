
import random

board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

def print_board():
    for row in board:
        print("|".join(row))
        print("-" * 5)

def check_winner(symbol):
    for i in range(3):
        if all(board[i][j] == symbol for j in range(3)):
            return True

        if all(board[j][i] == symbol for j in range(3)):
            return True

    if all(board[i][i] == symbol for i in range(3)):
        return True

    if all(board[i][2-i] == symbol for i in range(3)):
        return True

    return False

def computer_move():
    # 1. Попытка выиграть
    # 2. Блокировка игрока
    for symbol in ["O", "X"]:
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = symbol

                    if check_winner(symbol):
                        board[i][j] = "O"
                        return

                    board[i][j] = " "

    # 3. Выбор центра
    if board[1][1] == " ":
        board[1][1] = "O"
        return

    # 4. Случайный свободный ход
    empty = []

    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                empty.append((i, j))

    if empty:
        i, j = random.choice(empty)
        board[i][j] = "O"


while True:
    print_board()

    row = int(input("Введите строку (0-2): "))
    col = int(input("Введите столбец (0-2): "))

    if board[row][col] != " ":
        print("Клетка занята!")
        continue

    board[row][col] = "X"

    if check_winner("X"):
        print_board()
        print("Вы выиграли!")
        break

    if all(board[i][j] != " " for i in range(3) for j in range(3)):
        print_board()
        print("Ничья!")
        break

    computer_move()

    if check_winner("O"):
        print_board()
        print("Компьютер выиграл!")
        break
