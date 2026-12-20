n = 9
board = [
    [3, 0, 6, 5, 0, 8, 4, 0,0],
    [5, 2, 0, 0, 0, 0, 0, 0, 0],
    [0, 8, 7, 0, 0, 0, 0, 3, 1],
    [0, 0, 3, 0, 1, 0, 0, 8, 0],
    [9, 0, 0, 8, 6, 3, 0, 0, 5],
    [0, 5, 0, 0, 9, 0, 6, 0, 0],
    [1, 3, 0, 0, 0, 0, 2, 5, 0],
    [0, 0, 0, 0, 0,0,0,7,4],
    [0, 0, 5, 2, 0, 6, 3, 0, 0]
    ]
def safe(row, col, num):
    for i in range(9):
        if board[i][col] == num:
            return False
        if board[row][i] == num:
            return False
    start_row = (row//3)*3
    start_col = (col//3)*3
    for i in range(start_row, start_row +3):
        for j in range(start_col, start_col+3):
            if board[i][j] == num:
                return False
    return True

def solve():
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                for num in range(1, 10):
                    if safe(row, col, num):
                        board[row][col] = num
                        if solve():
                            return True
                        board[row][col] = 0
                return False
    return True
n = 9
board = [
    [3, 0, 6, 5, 0, 8, 4, 0, 0],
    [5, 2, 0, 0, 0, 0, 0, 0, 0],
    [0, 8, 7, 0, 0, 0, 0, 3, 1],
    [0, 0, 3, 0, 1, 0, 0, 8, 0],
    [9, 0, 0, 8, 6, 3, 0, 0, 5],
    [0, 5, 0, 0, 9, 0, 6, 0, 0],
    [1, 3, 0, 0, 0, 0, 2, 5, 0],
    [0, 0, 0, 0, 0, 0, 0, 7, 4],
    [0, 0, 5, 2, 0, 6, 3, 0, 0]
    ]

if solve():
    print("Solved Sudoku:")
    for row in board:
        print(row) 
else:
    print("No solution.")    