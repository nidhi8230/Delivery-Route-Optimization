
from graph import G
import networkx as nx

print("DELIVERY SHORTEST PATH SYSTEM")
print("--------------------------------")

# Starting location
start = "A"

# Destination location
end = "D"

# Find shortest path using Dijkstra algorithm
path = nx.dijkstra_path(
    G, start, end, weight="weight"
)

# Calculate total distance
distance = nx.dijkstra_path_length(
    G, start, end, weight="weight"
)

# Display result
print("Starting Location:", start)
print("Destination:", end)
print("Shortest Route:", path)
print("Total Distance:", distance, "KM")
