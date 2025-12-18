# This exercise is Part 4 of 4 of the Tic Tac Toe exercise series. 
# Ask the players if they want to play again and keep a running tally of who won more - Player 1 or Player 2.

def start_game(user_1, user_2):
    tictactoe = [['_','_','_'], 
                ['_','_','_'], 
                ['_','_','_']]
    user_dict = {user_1: 'X', user_2: 'O'}
    choices = ['top left', 'top center', 'top right', 'center left', 'center', 'center right', 'bottom left', 'bottom center', 'bottom right']
    return tictactoe, user_dict, choices

def play(arr, user, choices, user_dict):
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

def is_winner(arr, user, choices, user_dict):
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
            print(f"\n{user}, congratulations you won!\n")
            return "win"
    if choices == []:
        print("\nIt's a tie!")
        return "tie" 
    return None

def print_board(arr):
    print('\n'.join([' '.join(row) for row in arr]))

def change_user(user, user_1, user_2):
    return user_2 if user == user_1 else user_1

def continue_playing():
    while True:
        play_again = input("\nContinue playing? Enter 'Y' for yes or 'N' for no ---> ").strip().lower()
        if play_again == 'n':
            exit()
        elif play_again == 'y':
            break
        print("\nPlease enter one of the choices mentioned from the input.\n")

user_1 = input("User 1, enter your name ---> ").strip().title().split()
user_2 = input("User 2, enter your name ---> ").strip().title().split()
user_1, user_2 = " ".join(user_1), " ".join(user_2)
current_user = user_1
user_1_score, user_2_score, games = 0, 0, 0
tictactoe, user_dict, choices = start_game(user_1, user_2)
while True:
    tictactoe, choices = play(tictactoe, current_user, choices, user_dict)
    print_board(tictactoe)
    result = is_winner(tictactoe, current_user, choices, user_dict)
    if result == "win":
        games+=1
        if current_user == user_1:
            user_1_score+=1
        else:
            user_2_score+=1
        print(f"\n----------------------------\nGAME {games}:\n{user_1} wins: {user_1_score}\n{user_2} wins: {user_2_score}" \
        "\n----------------------------")
        continue_playing()
        tictactoe, user_dict, choices = start_game(user_1, user_2)
    elif result == "tie":
        games+=1
        continue_playing()
        tictactoe, user_dict, choices = start_game(user_1, user_2)
    current_user = change_user(current_user, user_1, user_2)