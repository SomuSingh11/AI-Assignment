import heapq

# A* on a weighted graph
# The graph structure is 'node': [ (neighbor, cost), ... ]
graph = {
    'S': [('A', 1), ('B', 4)],
    'A': [('S', 1), ('B', 2), ('C', 5), ('G', 12)],
    'B': [('S', 4), ('A', 2), ('C', 2)],
    'C': [('A', 5), ('B', 2), ('G', 3)],
    'G': [('A', 12), ('C', 3)]
}

# Heuristic (h-cost): Estimated distance from node to goal 'G'
# This MUST be admissible (never overestimates the true cost)
# Here, it's the straight-line distance (for example)
heuristics = {
    'S': 7,
    'A': 6,
    'B': 4,
    'C': 2,
    'G': 0
}

def a_star_search(graph, heuristics, start, goal):
    """
    Implements the A* search algorithm for a weighted graph.
    """
    
    # Priority queue: stores (f_cost, g_cost, node, path)
    # f_cost is the primary key for sorting
    open_set = [(heuristics[start], 0, start, [start])] # (f, g, node, path)
    
    # Use a set for visited for O(1) lookup
    # Note: In a strict A*, we track 'closed_set'.
    # A 'visited' set works here because our heuristic is consistent.
    visited = set()

    while open_set:
        # Pop the node with the lowest f_cost
        (f_cost, g_cost, current_node, path) = heapq.heappop(open_set)

        # If we've already found a better path to this node, skip
        if current_node in visited:
            continue
            
        visited.add(current_node)

        # --- Goal Check ---
        if current_node == goal:
            print("A* Search: Goal Reached!")
            print(f"  Path: {' -> '.join(path)}")
            print(f"  Total Cost (g-cost): {g_cost}")
            return path, g_cost

        # --- Explore Neighbors ---
        for neighbor, edge_cost in graph.get(current_node, []):
            if neighbor not in visited:
                # g_cost: cost from start to this neighbor
                new_g_cost = g_cost + edge_cost
                
                # h_cost: heuristic from neighbor to goal
                h_cost = heuristics[neighbor]
                
                # f_cost: total estimated cost
                new_f_cost = new_g_cost + h_cost
                
                # Add to priority queue
                heapq.heappush(open_set, (new_f_cost, new_g_cost, neighbor, path + [neighbor]))

    print("A* Search: No path found.")
    return None, 0

# --- Test A* ---
if __name__ == "__main__":
    print("--- A* Search Algorithm ---")
    a_star_search(graph, heuristics, 'S', 'G')