import numpy as np
import random

def create_board():
    return np.zeros((3, 3), dtype=int)

def display_board(board):
    symbols = {0: " ", 1: "X", 2: "O"}
    print("\nBoard:")
    for row in board:
        print(" | ".join(symbols[cell] for cell in row))
        print("-" * 9)

def possibilities(board):
    return [(i, j) for i in range(3) for j in range(3) if board[i][j] == 0]

def place_move(board, row, col, player):
    if board[row][col] == 0:
        board[row][col] = player
        return True
    return False

def random_place(board, player):
    row, col = random.choice(possibilities(board))
    board[row][col] = player

def check_win(board, player):
    for i in range(3):
        if all(board[i, :] == player) or all(board[:, i] == player):
            return True
    if all(board[i][i] == player for i in range(3)) or \
       all(board[i][2 - i] == player for i in range(3)):
        return True
    return False

def evaluate(board):
    if check_win(board, 1):
        return 1
    if check_win(board, 2):
        return 2
    if not possibilities(board):
        return -1
    return 0

def play_game():
    board = create_board()
    display_board(board)

    while True:
        # Human Move
        row = int(input("Enter row (0-2): "))
        col = int(input("Enter col (0-2): "))

        if not place_move(board, row, col, 1):
            print("Invalid move! Try again.")
            continue

        display_board(board)
        result = evaluate(board)
        if result != 0:
            break

        # Computer Move
        print("Computer's move...")
        random_place(board, 2)
        display_board(board)

        result = evaluate(board)
        if result != 0:
            break

    if result == 1:
        print("🎉 You Win!")
    elif result == 2:
        print("💻 Computer Wins!")
    else:
        print("🤝 It's a Draw!")

play_game()
