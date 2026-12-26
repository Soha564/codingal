def dfs(matrix, i, j, rows, cols):
    if i < 0 or j < 0 or i >= rows or j >= cols:
        return

    if matrix[i][j] == 0:
        return

    matrix[i][j] = 0

    dfs(matrix, i + 1, j, rows, cols)
    dfs(matrix, i - 1, j, rows, cols)
    dfs(matrix, i, j + 1, rows, cols)
    dfs(matrix, i, j - 1, rows, cols)


def count_islands(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    count = 0

    for i in range(rows):
        for j in range(cols):
            if matrix[i][j] == 1:
                count += 1
                dfs(matrix, i, j, rows, cols)

    return count


matrix = [
    [1, 1, 0, 0, 0],
    [1, 1, 0, 0, 1],
    [0, 0, 1, 0, 1],
    [0, 0, 0, 0, 0],
    [1, 0, 0, 1, 1]
]

print("Number of islands:", count_islands(matrix))