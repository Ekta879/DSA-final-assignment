# greedy_itinerary_planner.py

# Sample tourist spots data
spots = [
    {"name": "Museum", "fee": 500, "time": 2, "tags": ["history", "art"]},
    {"name": "National Park", "fee": 1000, "time": 5, "tags": ["nature", "adventure"]},
    {"name": "Temple Visit", "fee": 200, "time": 1, "tags": ["religion", "history"]},
    {"name": "Water Rafting", "fee": 1500, "time": 4, "tags": ["adventure"]},
    {"name": "Art Gallery", "fee": 300, "time": 2, "tags": ["art"]},
    {"name": "Botanical Garden", "fee": 400, "time": 3, "tags": ["nature"]},
]


def greedy_itinerary(budget, time_available, interest):
    itinerary = []
    total_cost = 0
    total_time = 0

    for spot in spots:
        if interest.lower() in spot["tags"]:
            if total_cost + spot["fee"] <= budget and total_time + spot["time"] <= time_available:
                itinerary.append(spot)
                total_cost += spot["fee"]
                total_time += spot["time"]

    return itinerary, total_cost, total_time


# ---- User Input Section ----
if __name__ == "__main__":
    print("=== Tourist Itinerary Planner (Greedy Approach) ===")

    budget = int(input("Enter your budget: "))
    time_available = int(input("Enter available time (in hours): "))
    interest = input("Enter your interest (history, art, nature, adventure, religion): ")

    itinerary, total_cost, total_time = greedy_itinerary(
        budget, time_available, interest
    )

    # ---- Output Section ----
    print("\n=== Your Suggested Itinerary ===")

    if itinerary:
        for spot in itinerary:
            print(f"- {spot['name']} (Fee: {spot['fee']}, Time: {spot['time']} hrs)")
        print(f"\nTotal Cost: {total_cost}")
        print(f"Total Time: {total_time} hours")
    else:
        print("No suitable spots found within your budget and time.")