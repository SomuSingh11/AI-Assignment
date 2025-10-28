import random

def generateRandomBoard(N):
    # Each column has one queen, placed randomly in one of the N rows
    return [random.randint(0, N - 1) for _ in range(N)]

def h(board):
    """Heuristic: number of attacking pairs of queens"""
    N = len(board)
    attacks = 0
    for i in range(N):
        for j in range(i + 1, N):
            # Same row
            if board[i] == board[j]:
                attacks += 1
            # Same diagonal
            elif abs(board[i] - board[j]) == abs(i - j):
                attacks += 1
    return attacks

def hillClimbingNQueens(N):
    board = generateRandomBoard(N)
    current_cost = h(board)
    
    while True:
        best_neighbor = None
        min_neighbor_cost = current_cost

        # Try moving each queen to every other row
        for col in range(N):
            for row in range(N):
                if board[col] == row:
                    continue
                neighbor_board = board.copy()
                neighbor_board[col] = row
                neighbor_cost = h(neighbor_board)
                
                if neighbor_cost < min_neighbor_cost:
                    min_neighbor_cost = neighbor_cost
                    best_neighbor = neighbor_board

        # If no better neighbor
        if min_neighbor_cost >= current_cost:
            if current_cost == 0:
                print("✅ Solution Found:")
                printBoard(board)
                return board
            else:
                print("❌ Stuck at local minimum!")
                printBoard(board)
                return None

        # Move to the best neighbor
        board = best_neighbor
        current_cost = min_neighbor_cost

def printBoard(board):
    N = len(board)
    for i in range(N):
        row = ""
        for j in range(N):
            if board[j] == i:
                row += " Q "
            else:
                row += " . "
        print(row)
    print()

# ---- MAIN EXECUTION ----
if __name__ == "__main__":
    N = int(input("Enter the number of queens (e.g., 8): "))
    hillClimbingNQueens(N)
