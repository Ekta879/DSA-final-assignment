# distance_calculator.py

import math


def distance(a, b):
    """
    Calculate Euclidean distance between two locations.
    Each location must have 'lat' and 'lon'.
    """
    return math.sqrt((a["lat"] - b["lat"])**2 + (a["lon"] - b["lon"])**2)


# Example usage
if __name__ == "__main__":
    print("=== Distance Calculator ===")

    # Input for Location A
    print("\nEnter coordinates for Location A:")
    lat1 = float(input("Latitude: "))
    lon1 = float(input("Longitude: "))
    location_a = {"lat": lat1, "lon": lon1}

    # Input for Location B
    print("\nEnter coordinates for Location B:")
    lat2 = float(input("Latitude: "))
    lon2 = float(input("Longitude: "))
    location_b = {"lat": lat2, "lon": lon2}

    # Calculate distance
    result = distance(location_a, location_b)

    print(f"\nDistance between the two locations: {result:.4f}")