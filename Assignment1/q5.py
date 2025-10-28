from collections import deque

# Maze: 0 = Path, 1 = Wall, S = Start, G = Goal
maze = [
    ['S', '0', '0', '1', '0', '0'],
    ['1', '0', '1', '0', '1', '0'],
    ['0', '0', '1', '0', '0', 'G'],
    ['0', '1', '0', '0', '1', '0'],
    ['0', '0', '0', '1', '0', '0'],
]

def find_start_goal(maze):
    for r, row in enumerate(maze):
        for c, val in enumerate(row):
            if val == 'S':
                start = (r, c)
            elif val == 'G':
                goal = (r, c)
    return start, goal

def get_neighbors(maze, r, c):
    neighbors = []
    rows, cols = len(maze), len(maze[0])
    for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] != '1':
            neighbors.append((nr, nc))
    return neighbors

def solve_maze_bfs(maze):
    start, goal = find_start_goal(maze)
    queue = deque([(start, [start])]) # (position, path_to_position)
    visited = set([start])
    
    while queue:
        (r, c), path = queue.popleft()
        
        if (r, c) == goal:
            return path, len(visited)
            
        for neighbor in get_neighbors(maze, r, c):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    return None, len(visited)

def solve_maze_dfs(maze):
    start, goal = find_start_goal(maze)
    stack = [(start, [start])] # (position, path_to_position)
    visited = set([start])
    
    while stack:
        (r, c), path = stack.pop()
        
        if (r, c) == goal:
            return path, len(visited)
            
        # Note: DFS marks visited *after* popping, 
        # but for maze pathfinding, we must mark *before* pushing
        # to avoid cycles. The "visited" count here is more
        # "added to frontier" to be comparable to BFS.
        # Let's adjust to be "nodes expanded"
        
        for neighbor in get_neighbors(maze, r, c):
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append((neighbor, path + [neighbor]))
    return None, len(visited)

# --- Comparison ---
if __name__ == "__main__":
    print("--- BFS vs DFS Maze Solver Comparison ---")
    
    print("\nSolving with BFS...")
    bfs_result, bfs_visited = solve_maze_bfs(maze)
    if bfs_result:
        print(f"  Path found: {bfs_result}")
        print(f"  Path length: {len(bfs_result)}")
        print(f"  States visited (expanded): {bfs_visited}")
    else:
        print("  No path found.")

    print("\nSolving with DFS...")
    dfs_result, dfs_visited = solve_maze_dfs(maze)
    if dfs_result:
        print(f"  Path found: {dfs_result}")
        print(f"  Path length: {len(dfs_result)}")
        print(f"  States visited (expanded): {dfs_visited}")
    else:
        print("  No path found.")
        