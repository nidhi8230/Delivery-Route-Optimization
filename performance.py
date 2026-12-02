
import networkx as nx
import matplotlib.pyplot as plt
import time

print("DELIVERY ROUTE PERFORMANCE ANALYSIS")
print("-----------------------------------")

sizes = [10, 50, 100, 200]
execution_times = []

for size in sizes:

    G = nx.complete_graph(size)

    for u, v in G.edges():
        G[u][v]["weight"] = ((u + v) % 9) + 1

    start_time = time.perf_counter()

    nx.dijkstra_path(
        G, 0, size - 1, weight="weight"
    )

    end_time = time.perf_counter()

    total_time = end_time - start_time

    execution_times.append(total_time)

    print(
        "Locations:", size,
        "| Execution Time:", round(total_time, 6), "seconds"
    )

# Draw performance graph
plt.figure(figsize=(8, 5))

plt.plot(
    sizes,
    execution_times,
    marker="o"
)

plt.xlabel("Number of Locations")
plt.ylabel("Execution Time (Seconds)")
plt.title("Shortest Path Performance Analysis")

plt.grid(True)

plt.savefig("performance.png")

plt.show()
