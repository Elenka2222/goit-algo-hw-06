import matplotlib.pyplot as plt
import networkx as nx
from collections import deque

def build_graph() -> nx.DiGraph:
    graph = nx.DiGraph()
    edges = [
        ("User", "API"),
        ("API", "Auth"),            
        ("API", "LoadBalancer"),    
        ("Auth", "API"),           
        ("LoadBalancer", "Model"),
        ("Model", "Data"),
        ("Model", "Cache"),
        ("Data", "Model"),    
        ("Cache", "Model"),   
    ]
    graph.add_edges_from(edges)
    return graph

def get_graph_layout() -> dict:
    return {
        "User": (0, 4),
        "API": (0, 3),
        "Auth": (-2, 2.5),       
        "LoadBalancer": (2, 2.5),
        "Model": (0, 1),
        "Data": (-1.5, 0),
        "Cache": (1.5, 0),
    }

# --- ALGORITHM LOGIC ---

def dfs_iterative_trace(graph: nx.DiGraph, start: str, end: str) -> list:
    """
    DFS with full trace (history).
    """
    stack = [(start, [start])] 
    visited = set()
    trace_history = [] 

    while stack:
        vertex, path = stack.pop()
        
        if trace_history:
            last_node = trace_history[-1]
            if not graph.has_edge(last_node, vertex):
                if len(path) >= 2:
                    trace_history.append(path[-2]) 

        trace_history.append(vertex)

        if vertex not in visited:
            if vertex == end:
                return trace_history
            
            visited.add(vertex)
           
            neighbors = set(graph.successors(vertex)) - visited
           
            sorted_neighbors = sorted(list(neighbors), reverse=True)
            
            for next_node in sorted_neighbors:
                stack.append((next_node, path + [next_node]))
                
    return trace_history

def bfs_iterative_path(graph: nx.DiGraph, start: str, end: str) -> list:
    queue = deque([(start, [start])])
    visited = set()

    while queue:
        vertex, path = queue.popleft()
        
        if vertex not in visited:
            if vertex == end:
                return path
            
            visited.add(vertex)
            
            neighbors = set(graph.successors(vertex)) - visited
            sorted_neighbors = sorted(list(neighbors))
            
            for next_node in sorted_neighbors:
                queue.append((next_node, path + [next_node]))
                
    return []


def draw_comparison(graph, pos, path_dfs, path_bfs):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 9))
    
    def get_path_labels(path):
        labels = {}
        if not path: return labels
        for i in range(len(path) - 1):
            edge = (path[i], path[i+1])
            labels[edge] = str(i + 1)
        return labels

    # ====== PLOT 1: DFS (Trace) ======
    dfs_edges = list(zip(path_dfs[:-1], path_dfs[1:])) if path_dfs else []
    dfs_labels = get_path_labels(path_dfs)
    steps_count = len(dfs_edges)

    node_colors_dfs = ['#ffcccc' if node in path_dfs else 'lightgray' for node in graph.nodes()]
    
    nx.draw_networkx_nodes(graph, pos, node_size=2500, node_color=node_colors_dfs, edgecolors='black', ax=ax1)
    nx.draw_networkx_labels(graph, pos, font_size=10, ax=ax1)
    nx.draw_networkx_edges(graph, pos, edge_color='gainsboro', width=1.0, arrowstyle='-|>', ax=ax1)
    
    nx.draw_networkx_edges(graph, pos, edgelist=dfs_edges, edge_color='red', width=2.5, 
                           arrowsize=20, arrowstyle='-|>', connectionstyle='arc3,rad=0.1', ax=ax1)
    
    nx.draw_networkx_edge_labels(graph, pos, edge_labels=dfs_labels, font_color='red', font_weight='bold', font_size=12, label_pos=0.7, ax=ax1)
    
    ax1.set_title(f"DFS Execution Trace (Deep Search)\nTotal Steps: {steps_count}", fontsize=14, fontweight='bold', color='darkred')
    
    dfs_desc = (
        f"DFS LOGIC ({steps_count} Steps):\n"
        "1-3. User -> API -> Auth -> Back to API.\n"
        "4-5. API -> LoadBalancer -> Model.\n"
        "6-7. Model -> Cache (Dead End) -> Back to Model.\n"
        "8. Finish: Model -> Data.\n"
        "Shows full backtracking behavior."
    )
    ax1.text(0.5, -0.15, dfs_desc, transform=ax1.transAxes, ha='center', va='top',
             fontsize=11, bbox=dict(facecolor='#ffe6e6', alpha=0.5, boxstyle='round,pad=0.5'))
    ax1.axis('off')

    # ====== PLOT 2: BFS (Shortest Path) ======
    bfs_edges = list(zip(path_bfs[:-1], path_bfs[1:])) if path_bfs else []
    bfs_labels = get_path_labels(path_bfs)
    
    node_colors_bfs = ['#ccffcc' if node in path_bfs else 'lightgray' for node in graph.nodes()]

    nx.draw_networkx_nodes(graph, pos, node_size=2500, node_color=node_colors_bfs, edgecolors='black', ax=ax2)
    nx.draw_networkx_labels(graph, pos, font_size=10, ax=ax2)
    nx.draw_networkx_edges(graph, pos, edge_color='gainsboro', width=1.0, arrowstyle='-|>', ax=ax2)
    
    nx.draw_networkx_edges(graph, pos, edgelist=bfs_edges, edge_color='green', width=2.5, 
                           arrowsize=20, arrowstyle='-|>', ax=ax2)

    nx.draw_networkx_edge_labels(graph, pos, edge_labels=bfs_labels, font_color='green', font_weight='bold', font_size=12, label_pos=0.5, ax=ax2)

    ax2.set_title(f"BFS Shortest Path (Layer Search)\nSteps: {len(bfs_edges)}", fontsize=14, fontweight='bold', color='darkgreen')
    
    bfs_desc = (
        "BFS LOGIC (4 Steps):\n"
        "1. Reaches 'API'.\n"
        "2. Finds 'LoadBalancer' (neighbor).\n"
        "3. Ignores deep dive into 'Auth'.\n"
        "4. Finds 'Data' via shortest route.\n"
        "Guarantees the shortest path."
    )
    ax2.text(0.5, -0.15, bfs_desc, transform=ax2.transAxes, ha='center', va='top',
             fontsize=11, bbox=dict(facecolor='#e6ffe6', alpha=0.5, boxstyle='round,pad=0.5'))
    ax2.axis('off')

    plt.suptitle(f"Algorithm Comparison: DFS (8 steps) vs BFS (4 steps)", fontsize=16)
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.25)
    plt.show()

if __name__ == "__main__":
    G = build_graph()
    positions = get_graph_layout()
    
    d_trace = dfs_iterative_trace(G, "User", "Data")
    b_path = bfs_iterative_path(G, "User", "Data")
    
    print(f"DFS Trace: {d_trace}")
    print(f"BFS Path:  {b_path}")
    
    draw_comparison(G, positions, d_trace, b_path)