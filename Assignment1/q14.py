import networkx as nx
import matplotlib.pyplot as plt

def is_valid(state):
    """Checks if a state in M&C problem is valid."""
    m_left, c_left, b_pos = state
    
    # Calculate missionaries and cannibals on the right bank
    m_right = 3 - m_left
    c_right = 3 - c_left
    
    # Check left bank
    if m_left > 0 and m_left < c_left:
        return False
        
    # Check right bank
    if m_right > 0 and m_right < c_right:
        return False
        
    return True

def get_mc_graph():
    """
    Generates the full state-space graph for the
    3 Missionaries and 3 Cannibals problem.
    """
    
    # Start state: (3M, 3C, Boat on Left)
    start_state = (3, 3, 1)
    
    # Use a set for all valid states we find (nodes)
    nodes = set()
    # Use a list for all valid transitions (edges)
    edges = []
    
    # Use a queue for BFS to explore all reachable states
    q = [start_state]
    visited = {start_state}
    
    # Possible moves (M, C)
    moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]
    
    while q:
        current_state = q.pop(0)
        nodes.add(current_state)
        
        m, c, b = current_state
        
        for dm, dc in moves:
            # New state depends on boat position
            if b == 1: # Boat is on Left, moving to Right
                new_state = (m - dm, c - dc, 0)
            else: # Boat is on Right, moving to Left
                new_state = (m + dm, c + dc, 1)
            
            # Check if the move is possible (e.g., non-negative people)
            if (0 <= new_state[0] <= 3) and (0 <= new_state[1] <= 3):
                # Check if the *resulting* state is valid
                if is_valid(new_state):
                    edges.append((current_state, new_state))
                    if new_state not in visited:
                        visited.add(new_state)
                        q.append(new_state)
                        
    return nodes, edges

# --- Main execution and Visualization ---
if __name__ == "__main__":
    
    # 1. Generate the graph components
    nodes, edges = get_mc_graph()
    
    # 2. Create the NetworkX graph
    G = nx.DiGraph() # Directed Graph
    
    # Use string representations for node labels
    str_nodes = [str(n) for n in nodes]
    str_edges = [(str(u), str(v)) for u, v in edges]
    
    G.add_nodes_from(str_nodes)
    G.add_edges_from(str_edges)
    
    print(f"--- M&C State-Space Graph ---")
    print(f"Total valid states (nodes): {G.number_of_nodes()}")
    print(f"Total valid transitions (edges): {G.number_of_edges()}")

    # 3. Visualize the graph
    plt.figure(figsize=(14, 10))
    
    # Use a layout for better node placement
    # pos = nx.spring_layout(G, k=0.8)
    pos = nx.kamada_kawai_layout(G)
    
    # Define colors for start and goal states
    start_node = str((3, 3, 1))
    goal_node = str((0, 0, 0))
    
    colors = []
    for node in G.nodes():
        if node == start_node:
            colors.append('green')
        elif node == goal_node:
            colors.append('red')
        else:
            colors.append('skyblue')
    
    nx.draw(G, pos,
            with_labels=True,
            node_color=colors,
            node_size=2000,
            font_size=10,
            font_weight='bold',
            edge_color='gray',
            arrows=True,
            arrowstyle='->',
            arrowsize=15)
            
    plt.title("State-Space Graph for 3 Missionaries and 3 Cannibals")
    plt.text(0, 1.1, f"Start (Green): {start_node}", transform=plt.gca().transAxes)
    plt.text(0, 1.05, f"Goal (Red): {goal_node}", transform=plt.gca().transAxes)
    plt.show()