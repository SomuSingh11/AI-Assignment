import heapq
import time

# --------------------------------------------
# Utility Functions
# --------------------------------------------
def heuristic(a, b):
    """Manhattan distance heuristic"""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def get_neighbors(node, grid):
    """Return valid neighboring cells"""
    directions = [(-1,0),(1,0),(0,-1),(0,1)]  # up, down, left, right
    neighbors = []
    rows, cols = len(grid), len(grid[0])
    for dx, dy in directions:
        nx, ny = node[0] + dx, node[1] + dy
        if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0:
            neighbors.append((nx, ny))
    return neighbors

def reconstruct_path(parent, start, goal):
    """Reconstruct path from parent dictionary"""
    path = []
    current = goal
    while current != start:
        path.append(current)
        current = parent[current]
    path.append(start)
    path.reverse()
    return path

# --------------------------------------------
# Best-First Search
# --------------------------------------------
def best_first_search(grid, start, goal):
    start_time = time.time()
    open_list = []
    heapq.heappush(open_list, (heuristic(start, goal), start))
    visited = set()
    parent = {}
    nodes_expanded = 0
    max_fringe = 1

    while open_list:
        max_fringe = max(max_fringe, len(open_list))
        _, current = heapq.heappop(open_list)
        nodes_expanded += 1

        if current == goal:
            end_time = time.time() - start_time
            path = reconstruct_path(parent, start, goal)
            return {
                'path': path,
                'cost': len(path) - 1,
                'nodes_expanded': nodes_expanded,
                'max_fringe': max_fringe,
                'time': end_time
            }

        visited.add(current)

        for neighbor in get_neighbors(current, grid):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                heapq.heappush(open_list, (heuristic(neighbor, goal), neighbor))
    
    return None

# --------------------------------------------
# A* Search
# --------------------------------------------
def a_star_search(grid, start, goal):
    start_time = time.time()
    open_list = []
    heapq.heappush(open_list, (0 + heuristic(start, goal), 0, start))
    g_cost = {start: 0}
    parent = {}
    visited = set()
    nodes_expanded = 0
    max_fringe = 1

    while open_list:
        max_fringe = max(max_fringe, len(open_list))
        _, cost, current = heapq.heappop(open_list)
        nodes_expanded += 1

        if current == goal:
            end_time = time.time() - start_time
            path = reconstruct_path(parent, start, goal)
            return {
                'path': path,
                'cost': g_cost[current],
                'nodes_expanded': nodes_expanded,
                'max_fringe': max_fringe,
                'time': end_time
            }

        visited.add(current)

        for neighbor in get_neighbors(current, grid):
            new_cost = g_cost[current] + 1
            if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                g_cost[neighbor] = new_cost
                parent[neighbor] = current
                f = new_cost + heuristic(neighbor, goal)
                heapq.heappush(open_list, (f, new_cost, neighbor))
    
    return None

# --------------------------------------------
# MAIN EXECUTION
# --------------------------------------------
if __name__ == "__main__":
    grid = [
        [0, 0, 0, 1, 0],
        [1, 1, 0, 1, 0],
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 1],
        [0, 0, 0, 0, 0]
    ]

    start = (0, 0)
    goal = (4, 4)

    print("Grid (0 = free, 1 = blocked):")
    for row in grid:
        print(row)
    print(f"\nStart: {start}")
    print(f"Goal: {goal}\n")

    best_result = best_first_search(grid, start, goal)
    a_star_result = a_star_search(grid, start, goal)

    print("=== Best-First Search Result ===")
    if best_result:
        print(f"Path: {best_result['path']}")
        print(f"Cost: {best_result['cost']}")
        print(f"Nodes Expanded: {best_result['nodes_expanded']}")
        print(f"Max Fringe Size: {best_result['max_fringe']}")
        print(f"Time Taken: {best_result['time']:.4f} sec\n")
    else:
        print("No path found.\n")

    print("=== A* Search Result ===")
    if a_star_result:
        print(f"Path: {a_star_result['path']}")
        print(f"Cost: {a_star_result['cost']}")
        print(f"Nodes Expanded: {a_star_result['nodes_expanded']}")
        print(f"Max Fringe Size: {a_star_result['max_fringe']}")
        print(f"Time Taken: {a_star_result['time']:.4f} sec\n")
    else:
        print("No path found.\n")

    print("=== Efficiency Comparison ===")
    print("""
Best-First Search:
- Expands nodes based only on heuristic (h)
- May find suboptimal path
- Faster but less accurate
- Time Complexity: O(b^m)
- Space Complexity: O(b^m)

A* Search:
- Expands nodes based on f(n) = g(n) + h(n)
- Always finds optimal path (if h is admissible)
- Slightly slower but more efficient overall
- Time Complexity: O(b^d)
- Space Complexity: O(b^d)
    """)
