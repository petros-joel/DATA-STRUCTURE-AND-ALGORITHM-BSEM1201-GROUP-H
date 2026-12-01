import heapq


# ==================================================
# DIJKSTRA'S ALGORITHM
# Finds shortest distances from a starting vertex
# ==================================================

def dijkstra(graph, start):
    distances = {vertex: float("inf") for vertex in graph}
    previous = {vertex: None for vertex in graph}

    distances[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_distance > distances[current_vertex]:
            continue

        for neighbor, weight in graph[current_vertex]:
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_vertex
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances, previous


# Reconstruct the shortest path
def get_path(previous, destination):
    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    return path[::-1]


# ==================================================
# PRIM'S ALGORITHM
# Finds a Minimum Spanning Tree
# ==================================================

def prim(graph, start):
    visited = set()
    minimum_tree = []
    total_cost = 0

    priority_queue = [(0, start, None)]

    while priority_queue and len(visited) < len(graph):
        weight, vertex, parent = heapq.heappop(priority_queue)

        if vertex in visited:
            continue

        visited.add(vertex)

        if parent is not None:
            minimum_tree.append((parent, vertex, weight))
            total_cost += weight

        for neighbor, edge_weight in graph[vertex]:
            if neighbor not in visited:
                heapq.heappush(
                    priority_queue,
                    (edge_weight, neighbor, vertex)
                )

    return minimum_tree, total_cost


# ==================================================
# DISPLAY RESULTS
# ==================================================

def display_results(graph, graph_name, destination):
    print("\n" + "=" * 50)
    print(graph_name)
    print("=" * 50)

    distances, previous = dijkstra(graph, "A")

    print("\nDIJKSTRA'S SHORTEST PATHS FROM A")
    print("--------------------------------")

    for vertex in graph:
        path = get_path(previous, vertex)
        print(
            f"A to {vertex}: "
            f"{' -> '.join(path)} | Cost: {distances[vertex]}"
        )

    if destination in graph:
        path = get_path(previous, destination)
        print("\nSHORTEST PATH TO", destination)
        print("Path:", " -> ".join(path))
        print("Total cost:", distances[destination])

    minimum_tree, total_cost = prim(graph, "A")

    print("\nPRIM'S MINIMUM SPANNING TREE")
    print("--------------------------------")

    for start, end, weight in minimum_tree:
        print(f"{start} - {end}: {weight}")

    print("Total minimum spanning tree cost:", total_cost)


# ==================================================
# FIGURE 1: LECTURER'S GRAPH
# ==================================================

graph1 = {
    "A": [("D", 4)],
    "B": [("D", 8), ("C", 2)],
    "C": [("B", 2), ("E", 5), ("J", 10)],
    "D": [("A", 4), ("B", 8), ("F", 6),
          ("G", 3), ("K", 6), ("H", 9)],
    "E": [("C", 5), ("H", 4), ("I", 9), ("J", 2)],
    "F": [("D", 6), ("G", 1), ("K", 7)],
    "G": [("F", 1), ("D", 3), ("K", 4)],
    "H": [("D", 9), ("E", 4), ("I", 3), ("K", 6)],
    "I": [("H", 3), ("E", 9), ("J", 7)],
    "J": [("C", 10), ("E", 2), ("I", 7), ("L", 1)],
    "K": [("F", 7), ("G", 4), ("D", 6), ("H", 6)],
    "L": [("J", 1)]
}


# ==================================================
# FIGURE 2: LECTURER'S GRAPH
# ==================================================

graph2 = {
    "A": [("B", 2), ("D", 15), ("I", 9)],
    "B": [("A", 2), ("C", 3), ("D", 5), ("E", 17)],
    "C": [("B", 3), ("E", 12), ("F", 18)],
    "D": [("A", 15), ("B", 5), ("E", 4), ("G", 6)],
    "E": [("B", 17), ("C", 12), ("D", 4),
          ("F", 13), ("G", 11), ("H", 7)],
    "F": [("C", 18), ("E", 13), ("H", 14)],
    "G": [("D", 6), ("E", 11), ("H", 19),
          ("I", 8), ("J", 1)],
    "H": [("E", 7), ("F", 14), ("G", 19), ("J", 16)],
    "I": [("A", 9), ("G", 8), ("J", 1)],
    "J": [("G", 1), ("H", 16), ("I", 1)]
}


# ==================================================
# RUN BOTH GRAPHS
# ==================================================

def main():
    display_results(graph1, "FIGURE 1", "L")
    display_results(graph2, "FIGURE 2", "J")


if __name__ == "__main__":
    main()