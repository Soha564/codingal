def find_non_cycle_nodes(graph):
    n = len(graph)
    visited = [False] * n
    rec_stack = [False] * n
    in_cycle = [False] * n

    def dfs(node):
        visited[node] = True
        rec_stack[node] = True

        for neighbour in graph[node]:
            if not visited[neighbour]:
                dfs(neighbour)
            elif rec_stack[neighbour]:
                in_cycle[node] = True
                in_cycle[neighbour] = True

        rec_stack[node] = False

    for i in range(n):
        if not visited[i]:
            dfs(i)

    print("Nodes not part of any cycle:")
    for i in range(n):
        if not in_cycleprint(i, end=" ")
graph = [
    [1],      
    [2],   
    [0, 3],  
    [4],     
    []        
]

find_non_cycle_nodes(graph)