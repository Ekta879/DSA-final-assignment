import math
import heapq


def safest_path(graph, start):
    # Distance in transformed graph: w(e) = -log(p)
    dist = {node: float("inf") for node in graph}
    dist[start] = 0.0

    # To reconstruct actual path
    parent = {node: None for node in graph}

    # Min-heap priority queue
    pq = [(0.0, start)]

    while pq:
        current_dist, node = heapq.heappop(pq)

        # Skip outdated entries+
        if current_dist > dist[node]:
            continue

        for neighbor, prob in graph[node]:
            if prob <= 0 or prob > 1:
                raise ValueError(f"Invalid probability {prob} on edge {node} -> {neighbor}")

            weight = -math.log(prob)
            new_dist = current_dist + weight

            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                parent[neighbor] = node
                heapq.heappush(pq, (new_dist, neighbor))

    return dist, parent


def reconstruct_path(parent, start, end):
    path = []
    current = end

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()

    if not path or path[0] != start:
        return []

    return path


def transformed_distance_to_probability(dist_value):
    if dist_value == float("inf"):
        return 0.0
    return math.exp(-dist_value)


def main():
    # Graph from Task 6 safety analysis
    graph = {
        "KTM": [("JA", 0.90), ("JB", 0.80)],
        "JA": [("KTM", 0.90), ("PH", 0.95), ("BS", 0.70)],
        "JB": [("KTM", 0.80), ("JA", 0.60), ("BS", 0.90)],
        "PH": [("JA", 0.95), ("BS", 0.85)],
        "BS": [("JA", 0.70), ("JB", 0.90), ("PH", 0.85)],
    }

    start = "KTM"

    dist, parent = safest_path(graph, start)

    print(f"Safest paths from {start}:\n")

    for node in graph:
        if node == start:
            continue

        path = reconstruct_path(parent, start, node)
        safety_probability = transformed_distance_to_probability(dist[node])

        if not path:
            print(f"Destination: {node}")
            print("Path: No path exists")
            print("Safety Probability: 0.0000\n")
        else:
            print(f"Destination: {node}")
            print("Path:", " -> ".join(path))
            print(f"Safety Probability: {safety_probability:.4f}")
            print()

    print("Transformed shortest distances:")
    for node, value in dist.items():
        print(f"{node}: {value:.6f}" if value != float("inf") else f"{node}: INF")


if __name__ == "__main__":
    main()