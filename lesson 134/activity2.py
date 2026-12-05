vertices = 4
edges = [
    (0, 1, 4),  # A to B
    (0, 2, 5),  # A to C
    (1, 3, -2), # B to D
    (2, 3, 3),  # C to D
    (0, 3, 10)  # A to D
]
distance = [float('inf')] * vertices

distance[0] = 0
for i in range(vertices - 1):
    for u, v, weight in edges:
        if distance[u] != float('inf'):
            if distance[u] + weight < distance[v]:
                distance[v] = distance[u] + weight
print("Shortest distances from A: ")

for i in range(vertices):
    print(chr(65 + i), "=", distance[i])