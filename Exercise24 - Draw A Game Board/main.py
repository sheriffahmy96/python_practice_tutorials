# Time for some fake graphics! Let’s say we want to draw game boards that look like this:

#  --- --- --- 
# |   |   |   | 
#  --- --- ---  
# |   |   |   | 
#  --- --- ---  
# |   |   |   | 
#  --- --- --- 

#  This one is 3x3 (like in tic tac toe).
# Ask the user what size game board they want to draw, and draw it for them to the screen using Python’s print statement.

def chessboard(size):
    try:
        size = size[0] #c We asked the user to enter 1 digit. If he enters more, we control this here by taking the first digit only.
        size = int(size)
        for _ in range(size):
            print(' ---' * size) 
            print('|   ' * (size+1))
        print(' ---' * size)
    except ValueError:
        print("Please enter a single digit number.")

user_input = input("Enter 1 digit ONLY for the size of the game board you want to draw. E.g: Enter 3 for 3x3, 4 for 4x4, etc. ---> ")
chessboard(user_input)