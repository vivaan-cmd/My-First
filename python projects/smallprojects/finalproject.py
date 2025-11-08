import random 
import re
class Board:
    def __init__(self, dim_size,num_bombs):
        #keeping track of these parameters
        self.dim_size = dim_size
        self.num_bombs = num_bombs
        #creating the board
        self.board=self. make_new_board()
        self.assign_values_to_board()
        # using a function 
        self.dug = set() #to keep track of which locations we've dug

    def assign_values_to_board(self):
        # since bombs have been planted lets assign values 0-8 for all the empty spaces
        # these numbers will represent how many neighboring bombs there are on the loc we have clicked on 
        # each empty space gets assigned a value from 0-8
        for c in range (self.dim_size):
            for r in range (self.dim_size):
                if self.board[r][c]=='*':
                    continue
                self.board[r][c]=self.get_num_neigh_bombs(r,c)

    def get_num_neigh_bombs(self,row,col):
        # iterates through all the neighboring postions and counts no of bombs 
        
        num_neigh_bombs=0# to make sure we don't go out of bounds we use max and min functions
        for r in range (max(0,row-1), min(self.dim_size-1,row+1)+1):
            for c in range(max(0,col-1),min(self.dim_size-1,col+1)+1):
                if r==row and c==col:# the box we have clicked on 
                    continue
                if self.board[r][c]=='*':
                    num_neigh_bombs+=1
        return num_neigh_bombs

    def dig(self, row, col):
        # dig at that location 
        # return true if successsful dig
        # return false if bomb is dug
        # few scenarios if position dug is bomb > game over 
        # if it is neighboring bmbs > successful dig 
        # if no neighboring bombs > recursively dig neighbors
        
        self.dug.add((row,col)) # keep track of places dug
        if self.board[row][col]=='*':
            return False
        elif self.board[row][col]>0:
            return True
        
        # recursively digging neighbours 
        for r in range (max(0,row-1), min(self.dim_size-1,row+1)+1):
            for c in range(max(0,col-1),min(self.dim_size-1,col+1)+1):
                if (r,c) in self.dug:
                    continue

                self.dig(r,c)# calling this function recursively 
        # until all neighboring loc are more than 0
        return True

    def print_board(self):
        # prints the board to the player 
        visible_board=[[None for i in range (self.dim_size)] for k in range(self.dim_size)]
        for row in range(self.dim_size):
            for col in range(self.dim_size):
                if (row,col) in self.dug:
                    visible_board[row][col]= str(self.board[row][col])
                else:
                    visible_board[row][col]=' '
        

        # formatting the board
        string_rep=''
        # creating indices
        indices=[i for i in range(self.dim_size)]
        indices_row='   '
        for idx in indices:
            indices_row+= f' {idx} |'
        string_rep+=indices_row +'\n'
        for i in range(len(visible_board)):
            row=visible_board[i]
            string_rep+=f'{i} |'
            for j in row:
                string_rep+=f' {j} |'
            string_rep+='\n'
        return string_rep
            

        
        

    def make_new_board(self):
        #generating a new board
        # planting bombs 
        # lists of lists 2d array 
        board=[]
        for i in range(self.dim_size):
            row=[]
            for k in range(self.dim_size):
                row.append(None)
            board.append(row)
        #plant the bombs
        bombs_planted=0
        while bombs_planted< self.num_bombs:
            loc=random.randint(0,self.dim_size**2-1)# picking a random location 
            row=loc//self.dim_size#if bomb exists in that location skips if not then places a bomb 
            col=loc%self.dim_size# runs unitl all bombs planted(10)
            if board[row][col]=='*':
                continue
            board[row][col]='*'
            bombs_planted+=1
        return board

def play(dim_size=10,num_bombs=10):
    board= Board(dim_size,num_bombs)
    #step 1: create the board and plant the bombs
    #step 2: show the user the board and ask for where they want to dig
    #step 3a: if location is a bomb, show game over message
    #step 3b: if location is not a bomb, dig recursively until each square is at least next to a bomb
    #step 4: repeat steps 2 and 3a/b until there are no more places to dig -> VICTORY!
    while len(board.dug)<dim_size**2-num_bombs:
        print(board.print_board())
        user_input= re.split(',(\\s)*',input("where would you like to dig? input as row,col: "))
        row=int(user_input[0])
        col=int(user_input[-1])
        if row<0 or row>=dim_size or col<0 or col>=dim_size:
            print("invalid location. try again")
            continue
        safe=board.dig(row,col)
        if not safe:
            print("GAME OVER You stepped on a landmine")
            board.dug=set((r,c) for r in range(dim_size) for c in range (dim_size))
            print(board.print_board())
            break
        
    if safe:
        print("congrats you win")

if __name__=='__main__':# good practice to include this in main file
    play()

# future prospects
#1.make it a 2d game using turtle
#2. incorporate flag adding system 
#3. make it multiplayer







