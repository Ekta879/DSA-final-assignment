import math
spots = [
    {
        "name": "Pashupatinath Temple",
        "lat": 27.7104,
        "lon": 85.3488,
        "fee": 100,
        "time": 2,
        "tags": ["culture", "religious"]
    },
    {
        "name": "Swayambhunath Stupa",
        "lat": 27.7149,
        "lon": 85.2906,
        "fee": 200,
        "time": 2,
        "tags": ["culture", "heritage"]
    },
    {
        "name": "Garden of Dreams",
        "lat": 27.7125,
        "lon": 85.3170,
        "fee": 150,
        "time": 1,
        "tags": ["nature", "relaxation"]
    },
    {
        "name": "Chandragiri Hills",
        "lat": 27.6616,
        "lon": 85.2458,
        "fee": 700,
        "time": 4,
        "tags": ["nature", "adventure"]
    }
]
def distance(a, b):
    return math.sqrt((a["lat"] - b["lat"])**2 + (a["lon"] - b["lon"])**2)

def plan_itinerary(budget, available_time, interest):
    itinerary = []
    total_cost = 0
    total_time = 0

    for spot in spots:
        if (interest in spot["tags"] and
            spot["fee"] <= budget and
            spot["time"] <= available_time):

            itinerary.append(spot)
            budget -= spot["fee"]
            available_time -= spot["time"]
            total_cost += spot["fee"]
            total_time += spot["time"]

    return itinerary, total_cost, total_time
def display_result(itinerary, total_cost, total_time):
    if not itinerary:
        print("\nNo suitable tourist spots found.")
        return

    print("\n=== Suggested Itinerary ===")
    for i, spot in enumerate(itinerary):
        print(f"{i+1}. {spot['name']}")
        print(f"   Fee: Rs. {spot['fee']}")
        print(f"   Time Required: {spot['time']} hours")
        print(f"   Tags: {', '.join(spot['tags'])}")

    print("\nTotal Cost: Rs.", total_cost)
    print("Total Time:", total_time, "hours")
    if len(itinerary) > 1:
        total_distance = 0
        for i in range(len(itinerary) - 1):
            total_distance += distance(itinerary[i], itinerary[i + 1])
        print("Estimated Travel Distance:", round(total_distance, 4), "units")
if __name__ == "__main__":
    print("=== Tourist Spot Optimizer ===")

    try:
        user_budget = int(input("Enter your budget (Rs): "))
        user_time = int(input("Enter available time (hours): "))
        user_interest = input("Enter interest (culture / nature / heritage / adventure): ").lower()

        itinerary, cost, time_used = plan_itinerary(
            user_budget, user_time, user_interest
        )

        display_result(itinerary, cost, time_used)

    except ValueError:
        print("Invalid input. Please enter numeric values for budget and time.")
