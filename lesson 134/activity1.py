graph = {
    'A': {'B': 2, 'C': 5},
    'B': {},
    'C': {'B': -10}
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