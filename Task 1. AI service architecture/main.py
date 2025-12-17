import matplotlib.pyplot as plt
import networkx as nx

def build_graph() -> nx.DiGraph:
    graph = nx.DiGraph()

    edges = [
        ("User", "API"),
        ("API", "Auth"),
        ("API", "LoadBalancer"),
        ("LoadBalancer", "Model"),
        ("Model", "Data"),
        ("Model", "Cache"),
    ]

    graph.add_edges_from(edges)
    return graph

def draw_graph(graph: nx.DiGraph) -> None:
    """Draw the directed graph with predefined layout and metrics."""
    positions = {
        "User": (0, 4),
        "API": (0, 3),
        "Auth": (-2, 2),
        "LoadBalancer": (2, 2),
        "Model": (0, 1),
        "Data": (-1.5, 0),
        "Cache": (1.5, 0),
    }

    labels = {
        node: (
            f"{node}\n"
            f"total={graph.degree(node)}\n"
            f"in={graph.in_degree(node)} out={graph.out_degree(node)}"
        )
        for node in graph.nodes()
    }

    plt.figure(figsize=(12, 9))

    nx.draw_networkx_nodes(
        graph,
        positions,
        node_size=3000,
        node_color="lightgray",
        edgecolors="black",
    )

    nx.draw_networkx_edges(
        graph,
        positions,
        arrows=True,
        arrowsize=22,
        edge_color="tab:blue",
    )

    nx.draw_networkx_labels(
        graph,
        positions,
        labels,
        font_size=10,
    )

    plt.title(
        f"AI Service Architecture "
        f"(Nodes: {graph.number_of_nodes()}, "
        f"Edges: {graph.number_of_edges()})"
    )
    plt.axis("off")
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    G = build_graph()
    draw_graph(G)
