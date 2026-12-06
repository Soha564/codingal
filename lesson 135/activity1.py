INF = float('inf')
dist = [
    [0, 3, 10, INF],
    [INF, 0, 2, 8],
    [INF, INF, 0, 1],
    [7, INF, INF, 0]
]

n = 4
for k in range(n):
    print("Using Verticex: ", chr(65+k))

    for i in range(n):
        for j in range(n):
            dist[i][j] = min(
                dist[i][j],
                dist[i][k] + dist[k][j] 
            )
    for row in dist:
        print(row)
    print()
print("Final shortest distance")
for row in dist:
        print(row)