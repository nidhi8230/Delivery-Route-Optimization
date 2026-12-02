
from graph import G
import networkx as nx

print("DELIVERY ROUTE TESTING")
print("----------------------")

# Test 1: Valid route
print("\nTest 1: Valid Route")

path = nx.dijkstra_path(G, "A", "D", weight="weight")
print("Route:", " -> ".join(path))

# Test 2: Invalid location
print("\nTest 2: Invalid Location")

start = "A"
end = "Z"

if start not in G or end not in G:
    print("PASS: Invalid location detected")

# Test 3: Same starting and ending location
print("\nTest 3: Same Location")

path = nx.dijkstra_path(G, "A", "A", weight="weight")
print("Route:", path)
print("Distance:", nx.dijkstra_path_length(G, "A", "A", weight="weight"))

# Test 4: Disconnected locations
print("\nTest 4: Disconnected Locations")

test_graph = nx.Graph()
test_graph.add_edge("A", "B", weight=5)
test_graph.add_node("C")

try:
    nx.dijkstra_path(test_graph, "A", "C", weight="weight")
except nx.NetworkXNoPath:
    print("PASS: No route found between A and C")
