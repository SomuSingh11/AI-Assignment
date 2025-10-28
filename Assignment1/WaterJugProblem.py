from collections import deque

def water_jug_problem(capacity4, capacity3, goal):
    """
    Solves the Water Jug Problem using a production system
    implemented with Breadth-First Search (BFS).
    """
    
    # State is (jug4, jug3)
    start_state = (0, 0)
    
    # 'q' stores (state, path_to_state)
    q = deque([(start_state, [start_state])])
    
    # 'visited' keeps track of states we've already seen
    visited = set()
    visited.add(start_state)
    
    while q:
        (current_state, path) = q.popleft()
        jug4, jug3 = current_state

        # --- Goal Check ---
        if jug4 == goal or jug3 == goal:
            print(f"Goal of {goal} gallons reached!")
            print("Path of states (jug4, jug3):")
            for step in path:
                print(step)
            return path

        # --- Production Rules ---
        
        # Rule 1: Fill 4-gallon jug
        next_state = (capacity4, jug3)
        if next_state not in visited:
            visited.add(next_state)
            q.append((next_state, path + [next_state]))

        # Rule 2: Fill 3-gallon jug
        next_state = (jug4, capacity3)
        if next_state not in visited:
            visited.add(next_state)
            q.append((next_state, path + [next_state]))

        # Rule 3: Empty 4-gallon jug
        next_state = (0, jug3)
        if next_state not in visited:
            visited.add(next_state)
            q.append((next_state, path + [next_state]))

        # Rule 4: Empty 3-gallon jug
        next_state = (jug4, 0)
        if next_state not in visited:
            visited.add(next_state)
            q.append((next_state, path + [next_state]))

        # Rule 5: Pour 4-gallon into 3-gallon
        pour_amount = min(jug4, capacity3 - jug3)
        next_state = (jug4 - pour_amount, jug3 + pour_amount)
        if next_state not in visited:
            visited.add(next_state)
            q.append((next_state, path + [next_state]))

        # Rule 6: Pour 3-gallon into 4-gallon
        pour_amount = min(jug3, capacity4 - jug4)
        next_state = (jug4 + pour_amount, jug3 - pour_amount)
        if next_state not in visited:
            visited.add(next_state)
            q.append((next_state, path + [next_state]))

    print("Goal cannot be reached.")
    return None

# --- Run the problem ---
# (4-gal jug, 3-gal jug, 2-gal goal)
if __name__ == "__main__":
    water_jug_problem(7, 6, 5)