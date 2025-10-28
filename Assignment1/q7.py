def get_manhattan_distance(state, goal_state):
    """
    Calculates the Manhattan Distance heuristic for an 8-puzzle state.
    
    State is a 3x3 tuple of tuples, e.g.:
    ((1, 2, 3), (4, 5, 6), (7, 8, 0))
    """
    
    total_distance = 0
    
    # Create a lookup map for goal positions for O(1) lookup
    goal_positions = {}
    for r in range(3):
        for c in range(3):
            goal_positions[goal_state[r][c]] = (r, c)

    for r in range(3):
        for c in range(3):
            tile = state[r][c]
            
            # We don't count the empty space (0)
            if tile != 0:
                # Get current (r, c) and goal (gr, gc)
                gr, gc = goal_positions[tile]
                
                # Calculate Manhattan distance: |x1 - x2| + |y1 - y2|
                distance = abs(r - gr) + abs(c - gc)
                total_distance += distance
                
    return total_distance

# --- Test the Heuristic ---
if __name__ == "__main__":
    # Goal state
    goal = (
        (1, 2, 3),
        (4, 5, 6),
        (7, 8, 0)
    )
    
    # An initial state
    initial = (
        (7, 2, 4),
        (5, 0, 6),
        (8, 3, 1)
    )
    
    # Let's manually check for tile 7:
    # Current: (0, 0), Goal: (2, 0) -> Distance = |0-2| + |0-0| = 2
    # Let's manually check for tile 1:
    # Current: (2, 2), Goal: (0, 0) -> Distance = |2-0| + |2-0| = 4
    
    h_cost = get_manhattan_distance(initial, goal)
    
    print(f"Goal State:\n{goal[0]}\n{goal[1]}\n{goal[2]}")
    print(f"\nInitial State:\n{initial[0]}\n{initial[1]}\n{initial[2]}")
    print(f"\nCalculated Manhattan Distance (h-cost): {h_cost}")