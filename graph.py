
import networkx as nx

G = nx.Graph()

G.add_nodes_from(["A", "B", "C", "D", "E"])

# Add roads with distances in kilometers
G.add_weighted_edges_from([
    ("A", "B", 4),
    ("A", "C", 2),
    ("B", "C", 1),
    ("B", "D", 5),
    ("C", "D", 8),
    ("C", "E", 10),
    ("D", "E", 2)
])

# Display delivery locations
print("DELIVERY ROUTE OPTIMIZATION SYSTEM")
print("----------------------------------")

print("Delivery Locations:")
print(list(G.nodes()))

print("\nRoad Connections:")

for road in G.edges(data=True):
    start = road[0]
    end = road[1]
    distance = road[2]["weight"]

    print(start, "->", end, "=", distance, "KM")

