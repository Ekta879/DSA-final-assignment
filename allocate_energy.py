def allocate_energy(hour, hour_demand):
    total_demand = sum(hour_demand.values())
    allocation = {}
    remaining = total_demand

    available = []
    for s in sources:
        if s["start"] <= hour <= s["end"]:
            available.append(s)
    available.sort(key=lambda x: x["cost"])

    for s in available:
        use = min(s["capacity"], remaining)
        allocation[s["id"]] = use
        remaining -= use
        if remaining <= 0:
            break

    return allocation, total_demand - remaining
if __name__ == "__main__":
    sources = [
        {"id": "solar", "start": 6, "end": 18, "capacity": 50, "cost": 1},
        {"id": "wind", "start": 0, "end": 23, "capacity": 30, "cost": 2},
        {"id": "grid", "start": 0, "end": 23, "capacity": 100, "cost": 3},
    ]
    hour = 10
    hour_demand = {
        "house1": 40,
        "house2": 30,
        "house3": 20
    }
    allocation, supplied = allocate_energy(hour, hour_demand)
    print("Energy Allocation:")
    for source, amount in allocation.items():
        print(f"  {source}: {amount} units")

    print("\nTotal Demand:", sum(hour_demand.values()))
    print("Total Supplied:", supplied)
