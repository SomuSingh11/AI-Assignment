import heapq
import matplotlib.pyplot as plt
import numpy as np

# --- A* Maze Solver ---

def get_manhattan_distance(pos1, pos2):
    """Manhattan distance heuristic for a grid."""
    (r1, c1) = pos1
    (r2, c2) = pos2
    return abs(r1 - r2) + abs(c1 - c2)

def a_star_maze(maze, start, goal):
    """
    Finds the shortest path in a grid maze using A*.
    """
    rows, cols = len(maze), len(maze[0])
    
    # Get valid neighbors (not obstacles, within bounds)
    def get_neighbors(r, c):
        neighbors = []
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] == 0:
                neighbors.append((nr, nc))
        return neighbors

    # (f_cost, g_cost, (row, col))
    open_set = [(get_manhattan_distance(start, goal), 0, start)]
    
    # came_from[node] = parent_node
    came_from = {}
    
    # g_score[node] = cost from start to node
    g_score = { (r,c): float('inf') for r in range(rows) for c in range(cols) }
    g_score[start] = 0
    
    # explored_nodes will store all nodes we have *expanded* (popped from open_set)
    explored_nodes = set()

    while open_set:
        f, g, current = heapq.heappop(open_set)
        
        # Add to our visualization set
        explored_nodes.add(current)
        
        if current == goal:
            # Reconstruct path
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1], explored_nodes # Return path and explored nodes

        for neighbor in get_neighbors(current[0], current[1]):
            new_g = g + 1 # Cost is 1 per step
            if new_g < g_score[neighbor]:
                # Found a better path to this neighbor
                g_score[neighbor] = new_g
                h = get_manhattan_distance(neighbor, goal)
                f = new_g + h
                heapq.heappush(open_set, (f, new_g, neighbor))
                came_from[neighbor] = current
                
    return None, explored_nodes # No path

# --- Visualization ---

def visualize_maze(maze, start, goal, path, explored):
    rows, cols = len(maze), len(maze[0])
    
    # 1: Black (Obstacle)
    # 0: White (Empty)
    img = np.array(maze, dtype=float)
    
    # 0.7: Blue (Explored)
    for node in explored:
        if node != start and node != goal:
            img[node] = 0.7 
            
    # 0.4: Green (Final Path)
    if path:
        for node in path:
            if node != start and node != goal:
                img[node] = 0.4 
                
    # 0.2: Red (Start/Goal)
    img[start] = 0.2
    img[goal] = 0.2

    plt.imshow(img, cmap='nipy_spectral', interpolation='nearest')
    plt.title("A* Maze Pathfinding")
    plt.xticks(range(cols))
    plt.yticks(range(rows))
    
    # Add legend manually (colors)
    plt.text(-1, rows + 0.5, "Black: Obstacle", color='black')
    plt.text(-1, rows + 1.0, "White: Empty", color='gray')
    plt.text(-1, rows + 1.5, "Blue: Explored", color='blue')
    plt.text(-1, rows + 2.0, "Green: Path", color='green')
    plt.text(-1, rows + 2.5, "Red: Start/Goal", color='red')
    
    plt.gca().invert_yaxis() # Match grid (0,0) at top-left
    plt.show()

# --- Run the Maze Solver ---
if __name__ == "__main__":
    # 0 = Path, 1 = Obstacle
    maze = [
        [0, 1, 0, 0, 0, 0, 1, 0],
        [0, 1, 0, 1, 0, 0, 1, 0],
        [0, 0, 0, 1, 0, 1, 0, 0],
        [0, 1, 1, 1, 0, 1, 1, 1],
        [0, 1, 0, 0, 0, 0, 0, 0],
        [0, 1, 0, 1, 1, 1, 1, 0],
        [0, 0, 0, 0, 0, 0, 1, 0]
    ]
    
    START = (0, 0)
    GOAL = (6, 7)

    # Solve the maze
    path, explored = a_star_maze(maze, START, GOAL)
    
    if path:
        print(f"Path found! Length: {len(path)}")
        print(path)
    else:
        print("No path found.")

    # Visualize the result
    visualize_maze(maze, START, GOAL, path, explored)