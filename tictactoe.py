import random
board=["_","_","_",
       "_","_","_",
       "_","_","_"]

curentplayer="X"
winner=None
gameRunning=True


#Printing the game board
def printBoard(board):
    
    print(board[0]+" | "+board[1]+" | "+board[2])
    print("----------")
    print(board[3]+" | "+board[4]+" | "+board[5])
    print("----------")
    print(board[6]+" | "+board[7]+" | "+board[8])

    
#take player input
def playerInput(board):
    inp=int(input("Enter a number 1-9:"))
    if inp>=1 and inp<=9 and board[inp-1]=="_":
        board[inp-1]=curentplayer
    else:
        print("Box already full")    

#check for win or tie
def checkRow(board):
    global winner
    if board[0]==board[1]==board[2] and board[0]!="_":
        winner=board[0]
        return True
    if board[3]==board[4]==board[5] and board[3]!="_":
        winner=board[3]
        return True
    if board[6]==board[7]==board[8] and board[6]!="_":
        winner=board[6]
        return True
def checkCollum(board):
    global winner
    if board[0]==board[3]==board[6] and board[0]!="_":
        winner=board[0]
        return True
    if board[1]==board[4]==board[7] and board[1]!="_":
        winner=board[1]
        return True
    if board[2]==board[5]==board[8] and board[2]!="_":
        winner=board[2]
        return True
def checkDig(board):
    global winner
    if board[0]==board[4]==board[8] and board[0]!="_":
        winner=board[0]
        return True
    if board[2]==board[4]==board[6] and board[2]!="_":
        winner=board[2]
        return True
def checkTie(board):
    global gameRunning
    
    if "_" not in board:
        printBoard(board)
        print("The game is a Tie!")
        gameRunning = False
def checkWine():
    if checkRow(board) or checkCollum(board) or checkDig(board):
        print(f"The winner is {winner}")        
#swich the player
def swichPlayer():
    global curentplayer
    if curentplayer=="X":
        curentplayer="O"
    else:
        curentplayer="X"  
#auto pick "O"
def auto(board):
    while curentplayer=="O":
        position = random.randint(0,8)
        if board[position]=="_":
            board[position] = "O"
            swichPlayer()          

#check for win or tie again
while gameRunning:
    printBoard(board)
    playerInput(board)
    checkWine()
    checkTie(board)
    swichPlayer()
    auto(board)
    checkWine()
    checkTie(board)
    
    
    
    
