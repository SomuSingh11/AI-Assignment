import math

# --- Board Representation ---
# 'X' = AI (Maximizer)
# 'O' = Player (Minimizer)
# '_' = Empty
AI_PLAYER = 'X'
HUMAN_PLAYER = 'O'
EMPTY_SLOT = '_'

def print_board(board):
    """Prints the Tic-Tac-Toe board."""
    for row in range(0, 9, 3):
        print(f" {board[row]} | {board[row+1]} | {board[row+2]} ")
        if row < 6:
            print("---|---|---")

# --- Heuristic Evaluation Function ---
def evaluate(board):
    """
    This is the heuristic (or utility) function.
    It checks if the game has been won, lost, or is a draw.
    Returns a score: +10 for AI win, -10 for Player win, 0 for draw.
    """
    # Define winning combinations (indices)
    win_patterns = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8], # Columns
        [0, 4, 8], [2, 4, 6]             # Diagonals
    ]
    
    for pattern in win_patterns:
        if board[pattern[0]] == board[pattern[1]] == board[pattern[2]]:
            if board[pattern[0]] == AI_PLAYER:
                return 10  # AI wins
            elif board[pattern[0]] == HUMAN_PLAYER:
                return -10 # Human wins
    
    # If no winner, check for a draw (no empty slots left)
    if EMPTY_SLOT not in board:
        return 0 # Draw
        
    return None # Game is not over

# --- Minimax Algorithm ---
def minimax(board, depth, is_maximizing_player):
    """
    Performs the Minimax algorithm to find the optimal score.
    """
    
    # Check if the game has ended (terminal node)
    score = evaluate(board)
    if score is not None:
        # Return the score from the heuristic function
        # We subtract depth so the AI prefers a faster win
        if score == 10:
            return score - depth
        if score == -10:
            return score + depth
        if score == 0:
            return 0
            
    # --- If game is not over, explore children ---
    
    if is_maximizing_player: # AI's turn (X)
        best_score = -math.inf
        for i in range(9):
            if board[i] == EMPTY_SLOT:
                board[i] = AI_PLAYER
                # Recurse, now it's the minimizer's turn
                best_score = max(best_score, minimax(board, depth + 1, False))
                board[i] = EMPTY_SLOT # Undo the move (backtrack)
        return best_score
        
    else: # Player's turn (O)
        best_score = +math.inf
        for i in range(9):
            if board[i] == EMPTY_SLOT:
                board[i] = HUMAN_PLAYER
                # Recurse, now it's the maximizer's turn
                best_score = min(best_score, minimax(board, depth + 1, True))
                board[i] = EMPTY_SLOT # Undo the move
        return best_score

# --- Function to Suggest the Best Move ---
def find_best_move(board):
    """
    Uses the heuristic and minimax to find the best
    possible move for the AI.
    """
    best_val = -math.inf
    best_move = -1
    
    # Iterate through all empty cells
    for i in range(9):
        if board[i] == EMPTY_SLOT:
            # Make the move
            board[i] = AI_PLAYER
            
            # Compute the score for this move using minimax
            # The next turn is the minimizer (human)
            move_val = minimax(board, 0, False)
            
            # Undo the move
            board[i] = EMPTY_SLOT
            
            # If this move's score is better than the best
            # score we've found so far, update it.
            if move_val > best_val:
                best_val = move_val
                best_move = i
                
    return best_move

# --- Test the AI ---
if __name__ == "__main__":
    
    # Create a test board state
    # O | X | O
    # X | X | _
    # _ | O | _
    test_board = [
        'O', 'X', 'O',
        'X', 'X', '_',
        '_', 'O', '_'
    ]
    
    print("--- Tic-Tac-Toe AI (Minimax) ---")
    print("Current Board State:")
    print_board(test_board)
    
    print("\nAI ('X') is thinking...")
    
    # Use the heuristic-based algorithm to find the best move
    ai_move = find_best_move(test_board)
    
    print(f"\nHeuristic evaluation suggests best move is: index {ai_move}")
    
    # Make the move
    test_board[ai_move] = AI_PLAYER
    
    print("\nBoard after AI's winning move:")
    print_board(test_board)