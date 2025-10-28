import heapq

# --- Heuristic Function (from Q7) ---

def get_manhattan_distance(state, goal_state, goal_positions):
    """Calculates the Manhattan Distance heuristic."""
    total_distance = 0
    for r in range(3):
        for c in range(3):
            tile = state[r][c]
            if tile != 0:
                gr, gc = goal_positions[tile]
                total_distance += abs(r - gr) + abs(c - gc)
    return total_distance

# --- Helper Functions for 8-Puzzle ---

def find_empty_space(state):
    """Returns the (row, col) of the empty space (0)."""
    for r in range(3):
        for c in range(3):
            if state[r][c] == 0:
                return r, c
    return None

def get_neighbors(state):
    """Generates all valid successor states from the current state."""
    neighbors = []
    r, c = find_empty_space(state)
    
    # Possible moves: Up, Down, Left, Right
    for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
        nr, nc = r + dr, c + dc
        
        # Check if the move is within the 3x3 grid
        if 0 <= nr < 3 and 0 <= nc < 3:
            # Create the new state by swapping 0 and the neighbor
            # We must use lists for mutability, then convert back to
            # immutable tuples to use in sets/dictionaries.
            state_list = [list(row) for row in state]
            state_list[r][c], state_list[nr][nc] = state_list[nr][nc], state_list[r][c]
            # Convert back to tuple of tuples
            new_state = tuple(tuple(row) for row in state_list)
            neighbors.append(new_state)
            
    return neighbors

def reconstruct_path(came_from, initial_state, goal_state):
    """Builds the path from start to goal."""
    path = []
    current = goal_state
    while current != initial_state:
        path.append(current)
        current = came_from[current]
    path.append(initial_state)
    return path[::-1] # Reverse the path to show start -> goal

# --- A* Solver Function ---

def solve_8_puzzle(initial_state, goal_state):
    """
    Solves the 8-Puzzle problem using A* with Manhattan Distance.
    """
    
    # Pre-calculate goal positions for the heuristic
    goal_positions = {}
    for r in range(3):
        for c in range(3):
            goal_positions[goal_state[r][c]] = (r, c)
            
    # Priority Queue: (f_cost, g_cost, state)
    # g_cost = number of moves from start (cost per move is 1)
    # h_cost = manhattan distance
    # f_cost = g_cost + h_cost
    
    initial_h = get_manhattan_distance(initial_state, goal_state, goal_positions)
    open_set = [(initial_h, 0, initial_state)] # (f, g, state)
    
    # came_from[state] = previous_state
    # Used to reconstruct the path
    came_from = {}
    
    # g_score[state] = cost of cheapest path from start to state
    g_score = {initial_state: 0}
    
    while open_set:
        f, g, current_state = heapq.heappop(open_set)
        
        # --- Goal Check ---
        if current_state == goal_state:
            path = reconstruct_path(came_from, initial_state, goal_state)
            return path, g # g is the total cost (moves)

        # --- Explore Neighbors ---
        for neighbor_state in get_neighbors(current_state):
            # g-cost to neighbor is current g-cost + 1
            new_g = g + 1
            
            # If this path to the neighbor is worse than one we've
            # already found, skip it.
            if neighbor_state in g_score and new_g >= g_score[neighbor_state]:
                continue
                
            # This is a new or better path
            g_score[neighbor_state] = new_g
            h = get_manhattan_distance(neighbor_state, goal_state, goal_positions)
            f = new_g + h
            
            came_from[neighbor_state] = current_state
            heapq.heappush(open_set, (f, new_g, neighbor_state))

    return None, 0 # No solution found

# --- Test the 8-Puzzle Solver ---
if __name__ == "__main__":
    # Define states as tuple of tuples (must be hashable)
    initial = (
        (1, 2, 3),
        (4, 0, 5),  # 0 is the empty space
        (7, 8, 6)
    )
    
    goal = (
        (1, 2, 3),
        (4, 5, 6),
        (7, 8, 0)
    )

    print("--- 8-Puzzle A* Solver ---")
    print(f"Initial State: {initial}")
    print(f"Goal State: {goal}")

    path, cost = solve_8_puzzle(initial, goal)

    if path:
        print(f"\nSolution Found!")
        print(f"Total Moves (Cost): {cost}")
        print("\nSequence of Moves:")
        for i, state in enumerate(path):
            print(f"Step {i}:")
            for row in state:
                print(f"  {row}")
    else:
        print("\nNo solution found.")