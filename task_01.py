import networkx as nx
import matplotlib.pyplot as plt

def build_graph():
    G = nx.DiGraph()

    edges = [
        # Терміни → Склади
        ("Термінал 1", "Склад 1", 25),
        ("Термінал 1", "Склад 2", 20),
        ("Термінал 1", "Склад 3", 15),
        ("Термінал 2", "Склад 3", 15),
        ("Термінал 2", "Склад 4", 30),
        ("Термінал 2", "Склад 2", 10),

        # Склади → Магазини
        ("Склад 1", "Магазин 1", 15),
        ("Склад 1", "Магазин 2", 10),
        ("Склад 1", "Магазин 3", 20),

        ("Склад 2", "Магазин 4", 15),
        ("Склад 2", "Магазин 5", 10),
        ("Склад 2", "Магазин 6", 25),

        ("Склад 3", "Магазин 7", 20),
        ("Склад 3", "Магазин 8", 15),
        ("Склад 3", "Магазин 9", 10),

        ("Склад 4", "Магазин 10", 20),
        ("Склад 4", "Магазин 11", 10),
        ("Склад 4", "Магазин 12", 15),
        ("Склад 4", "Магазин 13", 5),
        ("Склад 4", "Магазин 14", 10),
    ]

    for u, v, c in edges:
        G.add_edge(u, v, capacity=c)

    BIG = 10**6
    G.add_edge("Джерело", "Термінал 1", capacity=BIG)
    G.add_edge("Джерело", "Термінал 2", capacity=BIG)
    for i in range(1, 15):
        G.add_edge(f"Магазин {i}", "Сток", capacity=BIG)

    return G

def compute_max_flow(G):
    flow_value, flow_dict = nx.maximum_flow(
        G, "Джерело", "Сток", flow_func=nx.algorithms.flow.edmonds_karp
    )
    return flow_value, flow_dict

def draw_network(G, flow_dict):
    nodes_to_draw = [n for n in G.nodes if n not in {"Джерело", "Сток"}]
    edges_to_draw = [(u, v) for (u, v) in G.edges if u != "Джерело" and v != "Сток"]

    H = G.subgraph(nodes_to_draw)
    pos = nx.spring_layout(H, seed=7)

    plt.figure(figsize=(13, 7))
    nx.draw_networkx_nodes(H, pos, node_size=1200, node_color="skyblue")
    nx.draw_networkx_edges(H, pos, edgelist=edges_to_draw, arrowstyle="->", arrowsize=14, width=1.5)
    nx.draw_networkx_labels(H, pos, font_size=9)

    cap = nx.get_edge_attributes(G, "capacity")
    labels = {}
    for e in edges_to_draw:
        u, v = e
        f = flow_dict.get(u, {}).get(v, 0)
        c = cap.get(e, "")
        labels[e] = f"{f}/{c}"
    nx.draw_networkx_edge_labels(H, pos, edge_labels=labels, font_size=8)

    plt.title("Логістична мережа (потік/місткість)")
    plt.axis("off")
    plt.tight_layout()
    plt.show()

def print_summary(flow_dict):
    print("\nПоставки зі складів у магазини (фактичний потік):")
    for wh in ("Склад 1", "Склад 2", "Склад 3", "Склад 4"):
        for shop, f in flow_dict.get(wh, {}).items():
            if shop.startswith("Магазин") and f > 0:
                print(f"{wh} → {shop}: {f}")

if __name__ == "__main__":
    G = build_graph()
    flow_value, flow_dict = compute_max_flow(G)
    print(f"Максимальний потік: {flow_value}")
    draw_network(G, flow_dict)
    print_summary(flow_dict)

    # Перевірка вузького місця на вході
    total_in_from_terminals = sum(G["Термінал 1"]["Склад 1"]["capacity"],
                                  ) if False else (
        G["Термінал 1"]["Склад 1"]["capacity"]
        + G["Термінал 1"]["Склад 2"]["capacity"]
        + G["Термінал 1"]["Склад 3"]["capacity"]
        + G["Термінал 2"]["Склад 3"]["capacity"]
        + G["Термінал 2"]["Склад 4"]["capacity"]
        + G["Термінал 2"]["Склад 2"]["capacity"]
    )