sources = [
    {"id": "Solar", "capacity": 100, "cost": 2},
    {"id": "Wind", "capacity": 80, "cost": 3},
    {"id": "Hydro", "capacity": 120, "cost": 1.5},
    {"id": "Diesel", "capacity": 200, "cost": 5}
]

demand = {
    1: {"A": 90, "B": 60, "C": 50},
    2: {"A": 120, "B": 80, "C": 70},
    3: {"A": 60, "B": 40, "C": 30}
}

def allocate_energy(hour, district_demand):
    """
    Allocates energy based on priority:
    Renewable sources first, Diesel last
    """
    required_energy = sum(district_demand.values())
    allocation = {}
    supplied = 0

    for source in sources:
        if supplied >= required_energy:
            break

        available = source["capacity"]
        used = min(available, required_energy - supplied)

        if used > 0:
            allocation[source["id"]] = used
            supplied += used

    return allocation, supplied


total_cost = 0
renewable_energy = 0
used_diesel_hours = []

for hour, district_demand in demand.items():
    allocation, supplied = allocate_energy(hour, district_demand)
    required = sum(district_demand.values())

    print("Hour:", hour)
    print("Demand:", district_demand)
    print("Allocation:", allocation)

    fulfilment = (supplied / required) * 100
    print("Demand fulfilled:", round(fulfilment, 2), "%")

    for s in sources:
        if s["id"] in allocation:
            energy = allocation[s["id"]]
            cost = energy * s["cost"]
            total_cost += cost

            if s["id"] != "Diesel":
                renewable_energy += energy
            else:
                used_diesel_hours.append(hour)

    print("--------------------------------")

print("Total Cost:", total_cost)
print("Total Renewable Energy Used:", renewable_energy)
print("Diesel Used In Hours:", used_diesel_hours)
