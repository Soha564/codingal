def count_paths(graph, source, destination, visited):
    if source == destination:
        return 1

    visited[source] = True
    count = 0

    for i in graph[source]:
        if not visited[i]:
            count += count_paths(graph, i, destination, visited)

    visited[source] = False
    return count


graph = {
    0: [1, 2, 3],
    1: [3],
    2: [3],
    3: []
}

source = 0
destination = 3

visited = [False] * len(graph)

result = count_paths(graph, source, destination, visited)

print("Number of possible paths:", result)