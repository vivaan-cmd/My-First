matrix=[[-1,-1,-1],
        [-1,-1,-1],
        [-1,-1,-1]]

def make_play(matrix):
    player_marker=input("enter X if you wish to be cross or O if you wish to be circle")
    if player_marker=='X':
     computer_marker='O'
    elif player_marker=='O':
     computer_marker='X'
    print_matrix(matrix)
        

     
     
    while True:
        


        player_row,player_col=player_choice()
        while matrix[player_row][player_col]!=-1:
            print("enter a valid input")
            player_row,player_col=player_choice()


        matrix[player_row][player_col]=player_marker
        if tic_tac_toe_player(matrix,player_marker):
            print_matrix(matrix)
            print("the player won ")
        if not empty_space(matrix):
            print_matrix(matrix)
            print("it is a draw")
            break
            
        computer_row,computer_col=map(int, computer_choice(matrix))
        matrix[computer_row][computer_col]=computer_marker
        print_matrix(matrix)

        
            
            
        if tic_tac_toe_computer(matrix,computer_marker):
            print_matrix(matrix)
            print("the computer won ")
            break
        elif not empty_space(matrix):
            print_matrix(matrix)
            print("it is a draw")
            break


def player_choice():
    x_choice=input("enter the coordinates separated by comma")
    return map(int, x_choice.split(","))
   

def tic_tac_toe_player(matrix,player_marker):
    # check for the row
    for num in matrix:
        if num[0]==num[1]==num[2]==player_marker:
            return True
    # check for the column
    for i in range(3):
        if matrix[0][i]==matrix[1][i]==matrix[2][i]==player_marker:
            return True
    #check for the diagonal the first diagonal 
    count=0
    for j in range(3):
        if  matrix[j][j]==player_marker:
            count+=1
    if count==3:
        return True
    # check for the opposite diagonal 
    var=0
    for k in range (3):
        if matrix[k][len(matrix)-1-k]==player_marker:
            var+=1
    if var==3:
        return True

    return False

def computer_choice(matrix):
    import random
    choice=random.choice(make_list_rand(matrix))
    return choice




def empty_space(matrix):
    for i in range(3):
        for col in range(3):
            if matrix[i][col]==-1:
                return True
    return False
def make_list_rand(matrix):
    my_list=[]
    for i in range (3):
        for j in range(3):
            if matrix[i][j]==-1:
                my_list.append([i,j])
    return my_list

def tic_tac_toe_computer(matrix,computer_marker):
    # check for the row
    for num in matrix:
        if num[0]==num[1]==num[2]==computer_marker:
            return True
    # check for the column
    for i in range(3):
        if matrix[0][i]==matrix[1][i]==matrix[2][i]==computer_marker:
            return True
    #check for the diagonal the first diagonal 
    count=0
    for j in range(3):
        if  matrix[j][j]==computer_marker:
            count+=1
    if count==3:
        return True
    # check for the opposite diagonal 
    var=0
    for k in range (3):
        if matrix[k][len(matrix)-1-k]==computer_marker:
            var+=1
    if var==3:
        return True

    return False
def print_matrix(matrix):
    for row in matrix:
        print("|".join(str(x) for x in row))
    




make_play(matrix)