def is_valid(board,row,col,num):
    if num in board[row]:
        return False
    
    for i in range(9):
        if board[i][col]==num:
            return False
        
    box_row=(row//3)*3
    box_col=(col//3)*3
    for k in range(3):
        for j in range (3):
            if board[box_row+k][box_col+j]==num:
                return False
    return True

def sudoku_solver(board):
    for row in range(9):
        for col in range(9):
            if board[row][col]==0:
                for num in range(1,10):
                    if is_valid(board,row,col,num):
                        board[row][col]=num
                        if sudoku_solver(board):
                            return True
                        board[row][col]=0
                return False
    return True

def print_board(board):
    for k in range(9):
        for j in range(9):
            print(board[k][j],end=" ")
        print()

    
sudoku_board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [9, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 3, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

if sudoku_solver(sudoku_board):
    print("solved")
    print_board(sudoku_board)
else:
    print("no solution exists")