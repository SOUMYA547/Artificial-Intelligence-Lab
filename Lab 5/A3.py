import heapq

def ucs(graph, start, goal):
    pq = []
    heapq.heappush(pq, (0, start))
    visited = set()

    while pq:
        cost, node = heapq.heappop(pq)

        if node == goal:
            return cost

        if node in visited:
            continue

        visited.add(node)

        for neighbor, weight in graph.get(node, []):
            if neighbor not in visited:
                heapq.heappush(pq, (cost + weight, neighbor))

    return -1

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('C', 2), ('D', 5)],
    'C': [('D', 1)],
    'D': []
}

start = 'A'
goal = 'D'

result = ucs(graph, start, goal)
print("Minimum Cost:", result)

