import matplotlib.pyplot as plt
import networkx as nx

# --- 1. Graph Creation ---
def build_weighted_graph() -> nx.DiGraph:
    graph = nx.DiGraph()
    edges = [
        ("User", "API", 10),
        ("API", "Auth", 50),            # Slow (50ms)
        ("API", "LoadBalancer", 10),    # Fast (10ms)
        ("Auth", "API", 5),             # Return path from Auth
        ("LoadBalancer", "Model", 20),
        ("Model", "Data", 15),
        ("Model", "Cache", 5),          
        ("Data", "Model", 15),    
        ("Cache", "Model", 2),
    ]
    graph.add_weighted_edges_from(edges)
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

# --- 2. Dijkstra's Algorithm ---
def dijkstra_algorithm(graph: nx.DiGraph, start: str):
    distances = {vertex: float('infinity') for vertex in graph.nodes()}
    distances[start] = 0
    unvisited = list(graph.nodes())
    previous_nodes = {vertex: None for vertex in graph.nodes()}

    while unvisited:
        current_vertex = min(unvisited, key=lambda vertex: distances[vertex])

        if distances[current_vertex] == float('infinity'):
            break

        for neighbor in graph.neighbors(current_vertex):
            weight = graph[current_vertex][neighbor]['weight']
            distance = distances[current_vertex] + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous_nodes[neighbor] = current_vertex

        unvisited.remove(current_vertex)

    return distances, previous_nodes

def reconstruct_path(previous_nodes, start, end):
    path = []
    current_node = end
    while current_node is not None:
        path.append(current_node)
        if current_node == start:
            break
        current_node = previous_nodes[current_node]
    return path[::-1] if path and path[-1] == start else []

# --- 3. Report & Visualization ---

def generate_report_text(use_emoji=False):
    mark_bad = "❌" if use_emoji else "[REJECTED]"
    mark_good = "✅" if use_emoji else "[ACCEPTED]"
    
    text = (
        "ROUTE ANALYSIS REPORT\n"
        "=====================\n\n"
        "GOAL: User -> Data\n\n"
        
        "ROUTE A: Via Authentication (Slow)\n"
        "----------------------------------\n"
        "Path: User -> API -> Auth -> API -> LB -> Model -> Data\n"
        "Calc: 10 + 50 + 5 + 10 + 20 + 15\n"
        f"TOTAL COST: 110 ms {mark_bad}\n\n"
        
        "ROUTE B: Direct (Optimized)\n"
        "---------------------------\n"
        "Path: User -> API -> LoadBalancer -> Model -> Data\n"
        "Calc: 10 + 10 + 20 + 15\n"
        f"TOTAL COST: 55 ms  {mark_good} (WINNER)\n\n"
        
        "CONCLUSION:\n"
        "The algorithm compared edge weights (red numbers)\n"
        "and selected Route B because 55 < 110.\n"
        "The 'Auth' node was skipped due to high latency (50)."
    )
    return text

def draw_analysis(graph, pos, path, distances):
    fig, ax = plt.subplots(figsize=(15, 8))
    plt.subplots_adjust(right=0.60)

    path_edges = list(zip(path[:-1], path[1:])) if path else []
    node_labels = {node: node for node in graph.nodes()}
    node_colors = ['#add8e6' if node in path else 'lightgray' for node in graph.nodes()]
    
    nx.draw_networkx_nodes(graph, pos, node_size=3500, node_color=node_colors, edgecolors='black', ax=ax)
    nx.draw_networkx_labels(graph, pos, labels=node_labels, font_size=10, font_weight='bold', ax=ax)
    nx.draw_networkx_edges(graph, pos, edge_color='gainsboro', width=1.0, arrowstyle='-|>', arrowsize=15, ax=ax)
    nx.draw_networkx_edges(graph, pos, edgelist=path_edges, edge_color='blue', width=3.0, arrowstyle='-|>', arrowsize=25, ax=ax)
    
    edge_weights = nx.get_edge_attributes(graph, 'weight')
    nx.draw_networkx_edge_labels(graph, pos, edge_labels=edge_weights, font_color='red', font_size=11, label_pos=0.5, ax=ax)

    # Title and Layout
    final_cost = distances[path[-1]] if path else 0
    ax.set_title(f"Optimal Route Found: Cost {final_cost} ms", fontsize=16, fontweight='bold', color='navy')
    ax.set_xlim(-3, 3)
    ax.set_ylim(-1, 5)
    ax.axis('off')

    # Add explanation text
    plot_text = generate_report_text(use_emoji=False)
    plt.figtext(0.62, 0.5, plot_text, fontsize=11, fontfamily='monospace', va='center',
                bbox=dict(facecolor='#f0f8ff', alpha=1.0, boxstyle='round,pad=1', edgecolor='navy'))
    
    print("Opening visualization window...")
    plt.show(block=True) 


if __name__ == "__main__":
    G = build_weighted_graph()
    positions = get_graph_layout()
    START = "User"
    END = "Data"
    
    dists, prevs = dijkstra_algorithm(G, START)
    shortest_path = reconstruct_path(prevs, START, END)
    
    print("\n" + "="*40)
    print(generate_report_text(use_emoji=True))
    print("="*40 + "\n")
    
    draw_analysis(G, positions, shortest_path, dists)