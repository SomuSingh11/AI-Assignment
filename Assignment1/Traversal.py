from collections import deque

# Sample graph represented as an adjacency list
# This can be seen as a map of connected cities
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def bfs(graph, start_node):
    """
    Performs Breadth-First Search on a graph.
    """
    # Keep track of visited nodes to avoid cycles
    visited = set()
    
    # Use a deque (double-ended queue) for the frontier
    queue = deque([start_node])
    
    # Mark the start node as visited
    visited.add(start_node)
    
    path = []

    while queue:
        # Get the next node from the front of the queue
        current_node = queue.popleft()
        path.append(current_node)
        
        # Add all unvisited neighbors to the back of the queue
        for neighbor in graph.get(current_node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                
    return path

def dfs(graph, start_node):
    """
    Performs Depth-First Search on a graph (iterative version).
    """
    # Keep track of visited nodes
    visited = set()
    
    # Use a list as a stack for the frontier
    stack = [start_node]
    
    path = []

    while stack:
        # Get the next node from the top of the stack
        current_node = stack.pop()
        
        if current_node not in visited:
            visited.add(current_node)
            path.append(current_node)
            
            # Add unvisited neighbors to the top of the stack
            # We add them in reverse order to explore them alphabetically
            # (matches the typical recursive behavior)
            for neighbor in reversed(graph.get(current_node, [])):
                if neighbor not in visited:
                    stack.append(neighbor)
    
    return path

# --- Test the algorithms ---
if __name__ == "__main__":
    print(f"Graph: {graph}")
    
    start = 'A'
    print(f"\nStarting from node: {start}")
    
    bfs_path = bfs(graph, start)
    print(f"BFS Traversal: {bfs_path}")
    
    dfs_path = dfs(graph, start)
    print(f"DFS Traversal: {dfs_path}")