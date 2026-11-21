graph = {
    'A': {'B': 4, 'C': 1},
    'B': {'A': 4, 'C': 2, 'D': 1, 'E': 7},
    'C': {'A': 1, 'B': 2, 'D': 5},
    'D': {'B': 1, 'C': 5, 'E': 3},
    'E': {'B': 7, 'D': 3}
}
def dijikstra(graph, start):
    distance = {}
    visited = []

    for node in graph:
        distance[node] = float('inf')
    
    distance[start] = 0
    while len(visited) < len(graph):
        min_distance = float('inf')
        current = None
        for node in graph:
            if node not in visited and distance[node] < min_distance:
                min_distance = distance[node]
                current = node
        if current is None:
            break
        visited.append(current)

        for neighbour in graph[current]:
            if neighbour in graph[current]:
                new_distance = (
                    distance[current] + graph[current][neighbour]
                )
                if new_distance < distance[neighbour]:
                    distance[neighbour] = new_distance
    return distance
result = dijikstra(graph, 'A')
print(result)