import math
spots = [
    {"name": "Pashupatinath", "fee": 100, "tags": ["culture"], "x": 1, "y": 2},
    {"name": "Swayambhunath", "fee": 200, "tags": ["heritage"], "x": 2, "y": 3},
    {"name": "Garden of Dreams", "fee": 150, "tags": ["nature"], "x": 3, "y": 1},
]
def distance(a, b):
    return math.sqrt((a["x"] - b["x"])**2 + (a["y"] - b["y"])**2)

def plan_trip(budget, interest):
    itinerary = []
    total_cost = 0

    for spot in spots:
        if interest in spot["tags"] and spot["fee"] <= budget:
            itinerary.append(spot)
            budget -= spot["fee"]
            total_cost += spot["fee"]

    return itinerary, total_cost

def display_itinerary(itinerary, total_cost):
    if not itinerary:
        print("No suitable tourist spots found based on your preference.")
        return

    print("\nSuggested Itinerary:")
    for i, spot in enumerate(itinerary):
        print(f"{i+1}. {spot['name']} (Fee: Rs. {spot['fee']})")

    print("\nTotal Cost: Rs.", total_cost)
    if len(itinerary) > 1:
        total_distance = 0
        for i in range(len(itinerary) - 1):
            total_distance += distance(itinerary[i], itinerary[i + 1])
        print("Estimated Travel Distance:", round(total_distance, 2), "units")

if __name__ == "__main__":
    print("=== Tourist Spot Optimizer ===")

    user_budget = int(input("Enter your budget (Rs): "))
    user_interest = input("Enter your interest (culture / heritage / nature): ").lower()

    itinerary, cost = plan_trip(user_budget, user_interest)
    display_itinerary(itinerary, cost)
