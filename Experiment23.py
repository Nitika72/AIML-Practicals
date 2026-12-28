# Experiment 23: Write a Python program to implement a 3x3 Tic-Tac-Toe game-playing agent using the Min-Max algorithm (adversarial search).

board = [" "] * 9

def display():
    for i in range(0, 9, 3):
        print("|".join(board[i:i+3]))
        if i < 6:
            print("-----")

def winner():
    combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in combinations:
        if board[a] == board[b] == board[c] != " ":
            return board[a]

    return None

def minimax(is_max):
    result = winner()

    if result == "O":
        return 1
    if result == "X":
        return -1
    if " " not in board:
        return 0

    if is_max:
        best = -float("inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                best = max(best, score)

        return best

    else:
        best = float("inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                best = min(best, score)

        return best

def best_move():
    best_score = -float("inf")
    move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    return move

print("Tic-Tac-Toe Game")
print("You are X, Computer is O")

while True:
    display()

    move = int(input("Enter your position (1-9): ")) - 1

    if move < 0 or move > 8 or board[move] != " ":
        print("Invalid move! Try again.")
        continue

    board[move] = "X"

    if winner() == "X":
        display()
        print("You win!")
        break

    if " " not in board:
        display()
        print("Draw!")
        break

    computer_move = best_move()
    board[computer_move] = "O"

    if winner() == "O":
        display()
        print("Computer wins!")
        break

    if " " not in board:
        display()
        print("Draw!")
        break