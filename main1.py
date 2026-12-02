
from graph import G
import networkx as nx
import matplotlib.pyplot as plt
import csv


# 1. Display Delivery Locations
def show_locations():
    print("\nDELIVERY LOCATIONS")
    print("------------------")

    try:
        with open("data/locations.csv", "r", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            for row in reader:
                print(
                    "Location:", row["Location"],
                    "| Name:", row["Location_Name"]
                )

    except FileNotFoundError:
        print("Locations CSV file not found!")


# 2. Find Shortest Delivery Route
def find_shortest_route():
    print("\nSHORTEST DELIVERY ROUTE")
    print("-----------------------")

    start = input("Enter starting location (A-E): ").upper()
    end = input("Enter destination location (A-E): ").upper()

    if start not in G or end not in G:
        print("Invalid location! Please enter A, B, C, D or E.")
        return

    try:
        path = nx.dijkstra_path(G, start, end, weight="weight")

        distance = nx.dijkstra_path_length(
            G, start, end, weight="weight"
        )

        print("Shortest Route:", " -> ".join(path))
        print("Total Distance:", distance, "KM")

    except nx.NetworkXNoPath:
        print("No route available between these locations.")


# 3. Delivery Scheduling
def show_delivery_schedule():
    deliveries = [
        {"location": "B", "priority": 2, "time": 20},
        {"location": "C", "priority": 1, "time": 10},
        {"location": "D", "priority": 3, "time": 30},
        {"location": "E", "priority": 1, "time": 15}
    ]

    deliveries.sort(key=lambda x: x["priority"])

    print("\nDELIVERY SCHEDULE")
    print("-----------------")

    for delivery in deliveries:
        print(
            "Location:", delivery["location"],
            "| Priority:", delivery["priority"],
            "| Time:", delivery["time"], "minutes"
        )


# 4. Display Route Graph
def show_route_graph():
    positions = {
        "A": (0, 2),
        "B": (2, 3),
        "C": (2, 1),
        "D": (4, 3),
        "E": (4, 1)
    }

    path = nx.dijkstra_path(G, "A", "D", weight="weight")
    route_edges = list(zip(path, path[1:]))

    plt.figure(figsize=(8, 6))

    nx.draw(
        G,
        positions,
        with_labels=True,
        node_color="lightblue",
        node_size=2000
    )

    nx.draw_networkx_edge_labels(
        G,
        positions,
        edge_labels=nx.get_edge_attributes(G, "weight")
    )

    nx.draw_networkx_edges(
        G,
        positions,
        edgelist=route_edges,
        edge_color="green",
        width=4
    )

    plt.title("Optimized Delivery Route")
    plt.savefig("route.png")
    plt.show()


# 5. Performance Analysis
def performance_analysis():
    print("\nDELIVERY ROUTE PERFORMANCE ANALYSIS")
    print("-----------------------------------")

    sizes = [10, 50, 100, 200]
    execution_times = []

    for size in sizes:
        test_graph = nx.complete_graph(size)

        for u, v in test_graph.edges():
            test_graph[u][v]["weight"] = ((u + v) % 9) + 1

        start_time = __import__("time").perf_counter()

        nx.dijkstra_path(
            test_graph, 0, size - 1, weight="weight"
        )

        end_time = __import__("time").perf_counter()

        total_time = end_time - start_time
        execution_times.append(total_time)

        print(
            "Locations:", size,
            "| Execution Time:", round(total_time, 6), "seconds"
        )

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


# MAIN MENU
while True:
    print("\n================================")
    print(" DELIVERY ROUTE OPTIMIZATION")
    print("================================")
    print("1. Show Delivery Locations")
    print("2. Find Shortest Route")
    print("3. Show Delivery Schedule")
    print("4. Display Route Graph")
    print("5. Performance Analysis")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_locations()

    elif choice == "2":
        find_shortest_route()

    elif choice == "3":
        show_delivery_schedule()

    elif choice == "4":
        show_route_graph()

    elif choice == "5":
        performance_analysis()

    elif choice == "6":
        print("Thank you for using Delivery Route Optimization System!")
        break

    else:
        print("Invalid choice! Please try again.")