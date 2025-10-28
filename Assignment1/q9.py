import heapq

def greedy_best_first_search(graph, heuristics, start, goal):
    """
    Greedy Best-First Search (GBFS)
    - Chooses the next node based on the lowest heuristic (h)
    """
    visited = set()
    priority_queue = []
    heapq.heappush(priority_queue, (heuristics[start], start, [start]))  # (h(n), node, path)

    print("\nExploring Nodes (by heuristic value):")

    while priority_queue:
        h_val, current, path = heapq.heappop(priority_queue)

        print(f"Visiting Node: {current} (h={h_val})")

        if current == goal:
            print("\n✅ Goal Reached!")
            print(f"Path: {' -> '.join(path)}")
            print(f"Total Heuristic Cost: {heuristics[goal]}")
            return path, heuristics[goal]

        visited.add(current)

        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                heapq.heappush(priority_queue, (heuristics[neighbor], neighbor, path + [neighbor]))

    print("\n❌ Goal Not Reachable")
    return None, None


# --- Main Program ---
if __name__ == "__main__":
    print("=== Greedy Best-First Search ===")

    # Input number of nodes and edges
    n = int(input("Enter number of nodes: "))
    e = int(input("Enter number of edges: "))

    graph = {}
    print("\nEnter edges (format: A B means A -> B):")
    for _ in range(e):
        a, b = input().split()
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)  # If undirected

    print("\nEnter heuristic values for each node:")
    heuristics = {}
    for _ in range(n):
        node, h = input().split()
        heuristics[node] = int(h)

    start = input("\nEnter start node: ")
    goal = input("Enter goal node: ")

    # Perform search
    path, total_h = greedy_best_first_search(graph, heuristics, start, goal)
