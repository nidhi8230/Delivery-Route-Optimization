
import matplotlib.pyplot as plt
import networkx as nx
from graph import G

positions = {
    "A": (0, 2),
    "B": (2, 3),
    "C": (2, 1),
    "D": (4, 3),
    "E": (4, 1)
}

start = "A"
end = "D"

# Find shortest route
path = nx.dijkstra_path(G, start, end, weight="weight")

# Get edges of shortest route
route_edges = list(zip(path, path[1:]))

# Draw graph
plt.figure(figsize=(8, 6))

nx.draw(
    G,
    positions,
    with_labels=True,
    node_color="lightblue",
    node_size=2000,
    font_size=15
)

# Draw all road distances
nx.draw_networkx_edge_labels(
    G,
    positions,
    edge_labels=nx.get_edge_attributes(G, "weight")
)

# Highlight shortest route
nx.draw_networkx_edges(
    G,
    positions,
    edgelist=route_edges,
    edge_color="green",
    width=4
)

plt.title("Optimized Delivery Route: A to D")

plt.savefig("route.png")
plt.show()

print("Optimized Route:", " -> ".join(path))
print("Total Distance:",
      nx.dijkstra_path_length(G, start, end, weight="weight"), "KM")
