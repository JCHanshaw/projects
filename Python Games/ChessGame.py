##############
# chess game
#############


#####################################


board = []
empty = "|_|"

# create the board
for i in range(8):
    row = ["|_|" for i in range(8)]
    board.append(row)

for i in range(8) :
    board[6][i] = " p "
    board[1][i] = " p "
    
for i in [7, 0] :
    board[i][0], board[i][7] = " R " , " R "
    board[i][1], board[i][6] = " N " , " N "
    board[i][2], board[i][5] = " B ", " B "
    board[i][3] = " Q "
    board[i][4] = " K "

#################################################
# various functions
#################################################
# print out the board
def print_board() :
    print("\n"*5) # clear screen
    for i in range(8) : 
        for j in range(8) : 
            print(board[i][j], end = "")
            print("  ", end = "")
        print("\n")

# have function to turn letter indexing to list indexing
def letter_convert(letter): # letter is column
    letter = letter.upper()
    
    if letter == "A" : return 0
    if letter == "B" : return 1
    if letter == "C" : return 2
    if letter == "D" : return 3
    if letter == "E" : return 4
    if letter == "F" : return 5
    if letter == "G" : return 6
    if letter == "H" : return 7

def number_convert(number): # number is row
    number = 8 - (int(number))
    return number


    

#################################
# start game
#################################
print("Type 0 to end game")

turn = 1
# loop while both kings on board
while True :
    
    print_board()
    
    if turn % 2 != 0 :
        move = input("White's turn: ")
    else :
        move = input("Black's turn: ")

    # notation: [old piece][row][column] [space] [new piece][row][column]
    
    if move == "0" :
        break

    if len(move) != 7 :
        print("Wrong notation!!! Try again!!")

    
    old_square = move[0:3]
    new_square = move[4:7]

    print("old square =" , old_square)
    print("new square =" , new_square)



    # pull player's move
  
    
    old_row = number_convert(old_square[2])
    old_column = letter_convert(old_square[1])
    
    piece = board[old_row][old_column]
    

    new_row = number_convert(new_square[2])
    new_column = letter_convert(new_square[1])


    ########################################
    # check legal move
    ########################################
    print("\n" * 5 )
    
    if (piece == " K ") and not ((old_row == new_row + 1) or (old_row == new_row - 1) or (old_column == new_column + 1) or (old_column == new_column - 1)) :
        print("Illegal move!")
        continue
    elif (piece == " R ") and not ((old_row == new_row) or (old_column == new_column)) :
        print("Illegal move!")
        continue
    elif (piece == " p ") and not ((new_row > old_row) or (new_column == old_column)) :
        print("Illegal move!")
        continue
    elif (piece == " B " ) and not (True) : # idk how to check these 
        print("Illegal move!")
        continue
    elif (piece == " Q " ) and not (True) :
        print("Illegal move!")
        continue
    elif (piece == " N " ) and not (True) :
        print("Illegal move!")
        continue
    elif (piece == "[_]" ) :
        print("Illegal move!")
        continue

    
    
    
    #######################################
    # cause and effect
    ###########################################
    board[old_row][old_column], board[new_row][new_column] = empty, board[old_row][old_column]

    # increment
    turn += 1

    king_count = 0
    
    # check win condition
    for i in range(8) :
        for j in range(8) :
            if board[i][j] == " K " : king_count += 1
    if king_count < 2 :
        break 
            
# the end
print_board()

print("Game over!")