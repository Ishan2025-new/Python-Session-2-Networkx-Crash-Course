import networkx as nx
import matplotlib.pyplot as plt

G1 = nx.complete_graph(5)
G2 = nx.complete_graph(5)
G2 = nx.relabel_nodes(G2, {0: "A", 1: "B", 2: "C", 3: "D", 4: "E"})
G_connector = nx.from_edgelist([(4, "X"), ("X", "A")])

G = nx.compose_all([G1, G2, G_connector])

print(list(nx.connected_components(G)))
# print(list(nx.weakly_connected_components(G)))
# print(list(nx.strongly_connected_components(G)))

nx.draw_spring(G, with_labels=True)
plt.show()