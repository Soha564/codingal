def is_safe(vertex, graph, colours, colour, n):
    for i in range(n):
        if graph[vertex][i] == 1 and colours[i] == colour:
            return False
    return True


def solve_m_colouring(graph, m, colours, vertex, n):
    if vertex == n:
        return True

    for colour in range(1, m + 1):
        if is_safe(vertex, graph, colours, colour, n):
            colours[vertex] = colour

            if solve_m_colouring(graph, m, colours, vertex + 1, n):
                return True

            colours[vertex] = 0

    return False


def m_colouring(graph, m):
    n = len(graph)
    colours = [0] * n

    if solve_m_colouring(graph, m, colours, 0, n):
        print("Solution exists:")
        for i in range(n):
            print(f"Vertex {i}: Colour {colours[i]}")
    else:
        print("No solution exists.")

graph = [
    [0, 1, 1, 1],
    [1, 0, 1, 0],
    [1, 1, 0, 1],
    [1, 0, 1, 0]
]

m = 3

m_colouring(graph, m)