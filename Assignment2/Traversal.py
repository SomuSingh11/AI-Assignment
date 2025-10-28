from collections import deque
import time

# -----------------------------
# Puzzle State Representation
# -----------------------------
class PuzzleState:
    def __init__(self, board, parent=None, move=None, depth=0):
        self.board = board
        self.parent = parent
        self.move = move
        self.depth = depth
        self.blank_pos = self.find_blank()
    
    def find_blank(self):
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == 0:
                    return (i, j)
        return None
    
    def __eq__(self, other):
        return self.board == other.board
    
    def __hash__(self):
        return hash(str(self.board))
    
    def get_neighbors(self):
        neighbors = []
        i, j = self.blank_pos
        moves = [(-1, 0, 'UP'), (1, 0, 'DOWN'), (0, -1, 'LEFT'), (0, 1, 'RIGHT')]
        
        for di, dj, move_name in moves:
            ni, nj = i + di, j + dj
            if 0 <= ni < 3 and 0 <= nj < 3:
                new_board = [row[:] for row in self.board]
                new_board[i][j], new_board[ni][nj] = new_board[ni][nj], new_board[i][j]
                neighbors.append(PuzzleState(new_board, self, move_name, self.depth + 1))
        return neighbors


# -----------------------------
# Depth-First Search (DFS)
# -----------------------------
def dfs_8puzzle(initial, goal, max_depth=20):
    start_time = time.time()
    initial_state = PuzzleState(initial)
    goal_state = PuzzleState(goal)
    
    stack = [initial_state]
    visited = set()
    nodes_expanded = 0
    max_fringe_size = 1
    
    while stack:
        max_fringe_size = max(max_fringe_size, len(stack))
        current = stack.pop()
        nodes_expanded += 1
        
        if current == goal_state:
            path = []
            while current.parent:
                path.append(current.move)
                current = current.parent
            end_time = time.time() - start_time
            return {
                'path': path[::-1],
                'depth': len(path),
                'nodes_expanded': nodes_expanded,
                'max_fringe_size': max_fringe_size,
                'time': end_time
            }
        
        if current.depth >= max_depth:
            continue
        
        visited.add(current)
        for neighbor in reversed(current.get_neighbors()):
            if neighbor not in visited:
                stack.append(neighbor)
    
    return None


# -----------------------------
# Breadth-First Search (BFS)
# -----------------------------
def bfs_8puzzle(initial, goal):
    start_time = time.time()
    initial_state = PuzzleState(initial)
    goal_state = PuzzleState(goal)
    
    queue = deque([initial_state])
    visited = set([initial_state])
    nodes_expanded = 0
    max_fringe_size = 1
    
    while queue:
        max_fringe_size = max(max_fringe_size, len(queue))
        current = queue.popleft()
        nodes_expanded += 1
        
        if current == goal_state:
            path = []
            while current.parent:
                path.append(current.move)
                current = current.parent
            end_time = time.time() - start_time
            return {
                'path': path[::-1],
                'depth': len(path),
                'nodes_expanded': nodes_expanded,
                'max_fringe_size': max_fringe_size,
                'time': end_time
            }
        
        for neighbor in current.get_neighbors():
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    return None


# -----------------------------
# Helper Function
# -----------------------------
def print_board(board):
    for row in board:
        print(row)
    print()


# -----------------------------
# MAIN EXECUTION
# -----------------------------
if __name__ == "__main__":
    initial = [
        [1, 2, 3],
        [4, 0, 6],
        [7, 5, 8]
    ]
    goal = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 0]
    ]
    
    print("Initial State:")
    print_board(initial)
    print("Goal State:")
    print_board(goal)
    print("Running DFS and BFS...\n")

    dfs_result = dfs_8puzzle(initial, goal)
    bfs_result = bfs_8puzzle(initial, goal)
    
    print("=== DFS Result ===")
    if dfs_result:
        print(f"Path to goal: {dfs_result['path']}")
        print(f"Depth: {dfs_result['depth']}")
        print(f"Nodes Expanded: {dfs_result['nodes_expanded']}")
        print(f"Max Fringe Size: {dfs_result['max_fringe_size']}")
        print(f"Time Taken: {dfs_result['time']:.4f} sec\n")
    else:
        print("No solution found within depth limit.\n")

    print("=== BFS Result ===")
    if bfs_result:
        print(f"Path to goal: {bfs_result['path']}")
        print(f"Depth: {bfs_result['depth']}")
        print(f"Nodes Expanded: {bfs_result['nodes_expanded']}")
        print(f"Max Fringe Size: {bfs_result['max_fringe_size']}")
        print(f"Time Taken: {bfs_result['time']:.4f} sec\n")
    else:
        print("No solution found.\n")
    
    print("=== Complexity Comparison ===")
    print("""
DFS (Depth-First Search):
- Time Complexity: O(b^m), where b = branching factor, m = maximum depth
- Space Complexity: O(bm), because only one path is stored at a time

BFS (Breadth-First Search):
- Time Complexity: O(b^d), where d = depth of the shallowest solution
- Space Complexity: O(b^d), because all nodes at each level are stored in memory
    """)
