# This exercise is Part 3 of 4 of the Tic Tac Toe exercise series. When I did exercise 26 (part 2), I already finished the game.
# THIS IS REFACTORED CODE TO MAKE SOME IMPROVEMENTS (particularly how the user inputs where to make a move on the tictactoe board).

def play(arr, user, choices):
    row_map = {"top": 0, "center": 1, "bottom": 2}
    col_map = {"left": 0, "center": 1, "right": 2}
    while True:
        move = input(f"\n{user}, choose where you want to go: {', '.join(choices).upper()}.\n").lower()
        if move not in choices:
            print("\nPlease enter one of the choices mentioned from the input.\n")
            continue
        elif move == "center":
            arr[1][1] = user_dict.get(user)
        else:
            arr[row_map.get(move.split()[0])][col_map.get(move.split()[1])] = user_dict.get(user)
        choices.remove(move)
        return arr, choices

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
            return "win"
    if choices == []: 
        return "tie" 
    return None

def print_board(arr):
    print('\n'.join([' '.join(row) for row in arr]))

def change_user(current_user):
    return user_2 if current_user == user_1 else user_1

tictactoe = [['_','_','_'], 
             ['_','_','_'], 
             ['_','_','_']]
choices = ['top left', 'top center', 'top right', 'center left', 'center', 'center right', 'bottom left', 'bottom center', 'bottom right']
user_1 = input("User 1, enter your name ---> ").strip().title().split()
user_2 = input("User 2, enter your name ---> ").strip().title().split()
user_1, user_2 = " ".join(user_1), " ".join(user_2)
user_dict = {user_1: 'X', user_2: 'O'}
current_user = user_1
while True:
    tictactoe, choices = play(tictactoe, current_user, choices)
    print_board(tictactoe)
    result = is_winner(tictactoe, current_user, choices)
    if result == "win":
        print(f"\n{current_user}, congratulations you won!")
        break
    elif result == "tie":
        print("\nIt's a tie!")
        break
    current_user = change_user(current_user)