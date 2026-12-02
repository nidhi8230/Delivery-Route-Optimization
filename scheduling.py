
# Delivery scheduling using Greedy Algorithm

deliveries = [
    {"location": "B", "priority": 2, "time": 20},
    {"location": "C", "priority": 1, "time": 10},
    {"location": "D", "priority": 3, "time": 30},
    {"location": "E", "priority": 1, "time": 15}
]

print("GREEDY DELIVERY SCHEDULING")
print("--------------------------")

# Sort deliveries by priority
deliveries.sort(key=lambda x: x["priority"])

print("Delivery Schedule:")

for delivery in deliveries:
    print(
        "Location:", delivery["location"],
        "| Priority:", delivery["priority"],
        "| Delivery Time:", delivery["time"], "minutes"
    )
