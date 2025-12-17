# This exercise is Part 2 of 4 of the Tic Tac Toe exercise series.
# Given a 3x3 list of lists that represents a Tic Tac Toe game board, tell me which player has won (if any). 
# A Tic Tac Toe win is 3 in a row - either in a row, a column, or a diagonal. 

from random import randint

class NoSuchMoveError(Exception):
    pass

def play(arr, user, choices):
    move = input(f"\n{user.capitalize()}, choose where you want to go: {', '.join(choices).upper()}.\n").lower()
    try:
        if move not in choices:
            raise NoSuchMoveError  
        if 'top' in move:
            index_1 = 0
        elif 'center' in move:
            index_1 = 1
        elif 'bottom' in move:
            index_1 = 2

        if 'left' in move:
            arr[index_1][0] = user_dict.get(user)
        elif 'center' == move:
            arr[index_1][1] = user_dict.get(user)
        elif 'right' in move:
            arr[index_1][2] = user_dict.get(user)
        elif 'middle' in move:
            arr[index_1][1] = user_dict.get(user)
        print('\n'.join([' '.join(row) for row in arr]))
        choices.remove(move)
        return arr, user, choices
    except NoSuchMoveError:
        print("\nPlease enter one of the choices mentioned from the input.\n")
        return play(arr, user, choices)

# 'top left', 'top middle', 'top right', 'center left', 'center', 'center right', 'bottom left', 'bottom middle', 'bottom right'

def is_winner(arr, user, choices):
    winning_patterns = [
    # Rows
    [(0,0), (0,1), (0,2)],
    [(1,0), (1,1), (1,2)],
    [(2,0), (2,1), (2,2)],
    # Columns
    [(0,0), (1,0), (2,0)],
    [(0,1), (1,1), (2,1)],
    [(0,2), (1,2), (2,2)],
    # Diagonals
    [(0,0), (1,1), (2,2)],
    [(0,2), (1,1), (2,0)]
]
    for pattern in winning_patterns:
        if all(arr[row][col] == user_dict.get(user) for row, col in pattern):
            print(f"{user.capitalize()}, congratulations you won!\n")
            exit()
    if choices == []: # TIE
        print("\nIt's a tie!")
        exit()

def change_user(current_user):
    if current_user == user_1:
        current_user = user_2
        return current_user
    else:
        current_user = user_1
        return current_user

tictactoe = [['_','_','_'], 
             ['_','_','_'], 
             ['_','_','_']]
choices = ['top left', 'top middle', 'top right', 'center left', 'center', 'center right', 'bottom left', 'bottom middle', 'bottom right']
user_1 = input("User 1, enter you're name ---> ")
user_2 = input("User 2, enter you're name ---> ")
user_dict = {user_1: 'X', user_2: 'O'}
current_user = user_1
while True:
    tictactoe, current_user, choices = play(tictactoe, current_user, choices)
    is_winner(tictactoe, current_user, choices)
    current_user = change_user(current_user)







# OLD METHOD:
# def is_winner(arr, user, choices):
    # if arr[0][0] == arr[0][1] == arr[0][2] == user_dict.get(user): # --> TOP ROW
    #     print(f"{user.capitalize()}, congratulations you won!\n")
    #     print('\n'.join([' '.join(row) for row in arr]))
    #     exit()
    # if arr[0][0] == arr[1][0] == arr[2][0] == user_dict.get(user): # --> LEFT COLUMN
    #     print(f"{user.capitalize()}, congratulations you won!\n")
    #     print('\n'.join([' '.join(row) for row in arr]))
    #     exit()
    # if arr[0][0] == arr[1][1] == arr[2][2] == user_dict.get(user): # --> DIAGONAL RIGHT
    #     print(f"{user.capitalize()}, congratulations you won!\n")
    #     print('\n'.join([' '.join(row) for row in arr]))
    #     exit()
    # if arr[1][0] == arr[1][1] == arr[1][2] == user_dict.get(user): # --> CENTER ROW
    #     print(f"{user.capitalize()}, congratulations you won!\n")
    #     print('\n'.join([' '.join(row) for row in arr]))
    #     exit()
    # if arr[2][0] == arr[2][1] == arr[2][2] == user_dict.get(user): # --> BOTTOM ROW
    #     print(f"{user.capitalize()}, congratulations you won!\n")
    #     print('\n'.join([' '.join(row) for row in arr]))
    #     exit()
    # if arr[0][1] == arr[1][1] == arr[2][1] == user_dict.get(user): # --> CENTER COLUMN
    #     print(f"{user.capitalize()}, congratulations you won!\n")
    #     print('\n'.join([' '.join(row) for row in arr]))
    #     exit()
    # if arr[0][2] == arr[1][2] == arr[2][2] == user_dict.get(user): # --> RIGHT COLUMN
    #     print(f"{user.capitalize()}, congratulations you won!\n")
    #     print('\n'.join([' '.join(row) for row in arr]))
    #     exit()
    # if arr[0][2] == arr[1][1] == arr[2][0] == user_dict.get(user): # --> DIAGONAL LEFT
    #     print(f"{user.capitalize()}, congratulations you won!\n")
    #     print('\n'.join([' '.join(row) for row in arr]))
    #     exit()
    # if choices == []: # TIE
    #     print("\nIt's a tie!")
    #     exit()