hours = [6, 7]

demand = {
    6: {"A": 20, "B": 15, "C": 25},
    7: {"A": 22, "B": 16, "C": 28}
}

sources = [
    {"id": "S1", "type": "Solar", "capacity": 50, "start": 6, "end": 18, "cost": 1.0},
    {"id": "S2", "type": "Hydro", "capacity": 40, "start": 0, "end": 24, "cost": 1.5},
    {"id": "S3", "type": "Diesel", "capacity": 60, "start": 17, "end": 23, "cost": 3.0}
]

price = {"Solar": 1.0, "Hydro": 1.5, "Diesel": 3.0}


def allocate_energy(hour, demand_hour):
    print(f"\n===== Hour {hour} =====")

    allocation = {d: {"Solar": 0, "Hydro": 0, "Diesel": 0} for d in demand_hour}

    # Filter available sources
    available = [s.copy() for s in sources if s["start"] <= hour <= s["end"]]
    available.sort(key=lambda x: x["cost"])  # Greedy by cost

    remaining = demand_hour.copy()

    for src in available:
        cap = src["capacity"]
        for d in remaining:
            if remaining[d] > 0 and cap > 0:
                used = min(remaining[d], cap)
                allocation[d][src["type"]] += used
                remaining[d] -= used
                cap -= used

    print("District | Solar | Hydro | Diesel | Total | Demand")
    print("--------------------------------------------------")

    total_cost = 0

    for d in allocation:
        s = allocation[d]["Solar"]
        h = allocation[d]["Hydro"]
        di = allocation[d]["Diesel"]
        total = s + h + di

        cost = s * price["Solar"] + h * price["Hydro"] + di * price["Diesel"]
        total_cost += cost

        print(f"{d:^8} | {s:^5} | {h:^5} | {di:^6} | {total:^5} | {demand_hour[d]}")

    print(f"\nTotal Cost at Hour {hour}: Rs {total_cost}")


if __name__ == "__main__":
    print("\nSMART ENERGY GRID DISTRIBUTION")
    for h in hours:
        allocate_energy(h, demand[h])
