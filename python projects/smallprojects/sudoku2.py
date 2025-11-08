def find_empty_space(puzzle):
    #finding the empty space
    # our indices are 0-8
    for i in range(9):
        for j in range(9):
            if puzzle[i][j]==0:
                return i,j
    return None,None

def is_valid(puzzle,guess,row,col):
    #checks if guess made is valid in that spot
    # returns true if it is otherwise false
    # the checks are for row,col and 3x3 box
    if guess in puzzle[row]:
        return False
    # check for col
    for i in range(9):
        if puzzle[i][col]==guess:
            return False
    # check for the 3x3 matrix
    matrix_row=(row//3)*3 #this finds the first row and col of the 3x3 matrix
    matrix_col=(col//3)*3
    for j in range(matrix_row,matrix_row+3): # iterating through the matrix
        for k in range(matrix_col,matrix_col+3):
            if puzzle[j][k]==guess:
                return False
    return True

def sudoku_solver(puzzle):
    # solve sudoku using backtracking 
    # our input is a list of lists 
    # since lists are mutable we can mutate it to be the solution

    # Step 1-Choose where on the board can you make a guess? i.e. empty space
    # step1.1-if none is returned end since we allow valid inputs only
    row,col=find_empty_space(puzzle)
    if row == None:
        return True


    #step 2 try and make guesses on that index
    for guess in range (1,10):
        if is_valid(puzzle,guess,row,col):
            puzzle[row][col]=guess
            if sudoku_solver(puzzle):
                return True
        puzzle[row][col]=0
    return False

puzzle = [
    [0, 0, 0, 2, 6, 0, 7, 0, 1],
    [6, 8, 0, 0, 7, 0, 0, 9, 0],
    [1, 9, 0, 0, 0, 4, 5, 0, 0],
    [8, 2, 0, 1, 0, 0, 0, 4, 0],
    [0, 0, 4, 6, 0, 2, 9, 0, 0],
    [0, 5, 0, 0, 0, 3, 0, 2, 8],
    [0, 0, 9, 3, 0, 0, 0, 7, 4],
    [0, 4, 0, 0, 5, 0, 0, 3, 6],
    [7, 0, 3, 0, 1, 8, 0, 0, 0]
]





if sudoku_solver(puzzle):
    for i in puzzle:
        print(i)
else:
    print("it is unsolvable")

        

