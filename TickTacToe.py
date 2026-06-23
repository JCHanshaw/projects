# Tick Tac Toe Game

# Completed as a part of an assignment from "Python Essentials 1 | PCEP-30-02 Ready [English]" 
# From OpenEDG at edube.org



from random import randrange



def display_board(board):
    # The function accepts one parameter containing the board's current status
    # and prints it out to the console.


    print( """
        +-------+-------+-------+
        |       |       |       | """ )

    print("\
        |   ",board[0][0],"   |   ",board[0][1],"   |   ",board[0][2], "   |", sep = "", end = "")

    
    print( """
        |       |       |       |
        +-------+-------+-------+
        |       |       |       | """)
    print("\
        |   ",board[1][0],"   |   ",board[1][1],"   |   ",board[1][2], "   |", sep = "", end = "")
    print("""
        |       |       |       |
        +-------+-------+-------+
        |       |       |       | """)
    print("\
        |   ",board[2][0],"   |   ",board[2][1],"   |   ",board[2][2], "   |", sep = "", end = "")
    
    print("""
        |       |       |       |
        +-------+-------+-------+



            """, end = "") 





def enter_move(board):
    # The function accepts the board's current status, asks the user about their move, 
    # checks the input, and updates the board according to the user's decision.

    while True : 
        move = input("What is your move? \nEnter number here: ")
        if move == "0" : # early break condition
            return 0
       # this needs to use list of free fields function
        
        for i in range(0,len(board)):
           
            try:
               j = board[i].index(move)
               tup = (i, j)
              # print(tup)
               
               if tup in make_list_of_free_fields(board) :
                   board[tup[0]][tup[1]] = "O" 
                   return board
            except :
                continue

        print("Invalid Input!")
        
                



def make_list_of_free_fields(board):
    # The function browses the board and builds a list of all the free squares; 
    # the list consists of tuples, while each tuple is a pair of row and column numbers.

    free_fields = [] 

    for i in range(0,3) :
        for j in range(0,3) :
            try : 
                int(board[i][j])
                free_fields.append((i,j))
            except :
                continue
            


        
    return free_fields
    


def victory_for(board, sign):
    # The function analyzes the board's status in order to check if 
    # the player using 'O's or 'X's has won the game

    for i in range(len(board)) :
        if board[i] == [sign, sign, sign] :
            print(sign , "'s have won the game!!!", sep = "")
            return True
        
        x = [board[0][i] , board[1][i] , board[2][i]]
        
        if x == [sign, sign, sign] : 
            print(sign , "'s have won the game!!!", sep = "")
            return True

        x = [board[0][0] , board[1][1], board[2][2]]

        if x == [sign, sign, sign] : 
            print(sign , "'s have won the game!!!", sep = "")
            return True
        
        x = [board[2][0] , board[1][1], board[0][2]]

        if x == [sign, sign, sign] : 
            print(sign , "'s have won the game!!!", sep = "")
            return True


    return False


def draw_move(board):
    # The function draws the computer's move and updates the board.
    while True :
        comp_move = str(randrange(1,9))
       #  print(comp_move)
         
        for i in range(0,len(board)):
           
            try:
               j = board[i].index(comp_move)
               tup = (i, j)
               # print(tup)
               
               if tup in make_list_of_free_fields(board) :
                   board[tup[0]][tup[1]] = "X"
                   return board
            except :
                continue

        
    return 0

# the actual game takes place here

win = False

turn = 0


board = [ \
    ["1", "2" ,"3" ] , \
    ["4","X","6"] ,\
    ["7","8","9"] ] # set up playing field

display_board(board)

while True : # loop until win or draw condition
        
    if turn % 2 == 0 :
        board = enter_move(board)
        if board == 0 :
            break
        else: 
            win = victory_for(board, "O")
    else :   
        board = draw_move(board)
        win = victory_for(board, "X")

    display_board(board)

    if win == True : break
    elif make_list_of_free_fields(board) == [] : break
    else :     turn += 1 


print("Game Over!")

# end of code 