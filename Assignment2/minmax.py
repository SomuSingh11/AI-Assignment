# Minimax Algorithm for Tic Tac Toe
import math

# Initialize the board
board = [
    ['_', '_', '_'],
    ['_', '_', '_'],
    ['_', '_', '_']
]

# Function to print the board
def print_board(b):
    print("\n  0   1   2")
    for idx, row in enumerate(b):
        print(f"{idx} {' | '.join(row)}")
        if idx < 2:
            print("  -----------")
    print()

# Function to check for available moves
def is_moves_left(b):
    for row in b:
        if '_' in row:
            return True
    return False

# Evaluate board
def evaluate(b):
    # Checking Rows
    for row in b:
        if row[0] == row[1] == row[2] and row[0] != '_':
            return 10 if row[0] == 'X' else -10

    # Checking Columns
    for col in range(3):
        if b[0][col] == b[1][col] == b[2][col] and b[0][col] != '_':
            return 10 if b[0][col] == 'X' else -10

    # Checking Diagonals
    if b[0][0] == b[1][1] == b[2][2] and b[0][0] != '_':
        return 10 if b[0][0] == 'X' else -10
    if b[0][2] == b[1][1] == b[2][0] and b[0][2] != '_':
        return 10 if b[0][2] == 'X' else -10

    return 0  # No winner


# Minimax function
def minimax(b, depth, isMax):
    score = evaluate(b)

    # Terminal states
    if score == 10:
        return score - depth
    if score == -10:
        return score + depth
    if not is_moves_left(b):
        return 0

    if isMax:
        best = -math.inf
        for i in range(3):
            for j in range(3):
                if b[i][j] == '_':
                    b[i][j] = 'X'
                    best = max(best, minimax(b, depth + 1, False))
                    b[i][j] = '_'
        return best
    else:
        best = math.inf
        for i in range(3):
            for j in range(3):
                if b[i][j] == '_':
                    b[i][j] = 'O'
                    best = min(best, minimax(b, depth + 1, True))
                    b[i][j] = '_'
        return best


# Find the best move for X
def find_best_move(b):
    best_val = -math.inf
    best_move = (-1, -1)

    print("Evaluating all possible moves...")
    for i in range(3):
        for j in range(3):
            if b[i][j] == '_':
                b[i][j] = 'X'
                move_val = minimax(b, 0, False)
                b[i][j] = '_'
                print(f"Move ({i}, {j}): Value = {move_val}")

                if move_val > best_val:
                    best_val = move_val
                    best_move = (i, j)

    print(f"\nBest Value for Move: {best_val}")
    return best_move


# Game loop for playing
def play_game():
    print("=== Tic-Tac-Toe with Minimax AI ===")
    print("You are 'O', AI is 'X'")
    print("AI goes first!\n")

    game_board = [['_'] * 3 for _ in range(3)]
    print_board(game_board)

    # AI makes first move
    best_move = find_best_move(game_board)
    game_board[best_move[0]][best_move[1]] = 'X'
    print(f"AI (X) plays: Row = {best_move[0]}, Column = {best_move[1]}")
    print_board(game_board)

    while is_moves_left(game_board) and evaluate(game_board) == 0:
        # Human's turn
        while True:
            try:
                row = int(input("Enter row (0-2): "))
                col = int(input("Enter column (0-2): "))
                if 0 <= row <= 2 and 0 <= col <= 2 and game_board[row][col] == '_':
                    game_board[row][col] = 'O'
                    break
                else:
                    print("Invalid move! Try again.")
            except ValueError:
                print("Please enter valid numbers!")

        print("\nYour move:")
        print_board(game_board)

        if evaluate(game_board) == -10:
            print("🎉 You won!")
            return
        if not is_moves_left(game_board):
            print("It's a draw!")
            return

        print("AI is thinking...")
        best_move = find_best_move(game_board)
        game_board[best_move[0]][best_move[1]] = 'X'
        print(f"AI (X) plays: Row = {best_move[0]}, Column = {best_move[1]}")
        print_board(game_board)

        if evaluate(game_board) == 10:
            print("🤖 AI won!")
            return

    if not is_moves_left(game_board):
        print("It's a draw!")


# Test with initial empty board
if __name__ == "__main__":
    print("=== DEMO: Finding Best First Move ===")
    print("Initial Board:")
    print_board(board)
    best_move = find_best_move(board)
    print(f"\nThe Best Move for X is: Row = {best_move[0]}, Column = {best_move[1]}")

    # Ask to play
    play = input("\nDo you want to play against the AI? (yes/no): ").strip().lower()
    if play in ('yes', 'y'):
        play_game()
