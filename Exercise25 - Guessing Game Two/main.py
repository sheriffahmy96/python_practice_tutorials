# In a previous exercise, we’ve written a program that “knows” a number & asks a user to guess it.
# This time, we’re going to do exactly the opposite. 
# You, the user, will have in your head a number between 0 & 100. 
# The program will guess a number, and you, the user, will say whether it is too high, too low, or your number.
# At the end of this exchange, your program should print out how many guesses it took to get your number.

# The optimal solution uses BINARY SEARCH, where guessing a number between 0-100 takes a maximum of 7 guesses. 
# The maximum number of guesses is related to the power of 2, specifically the smallest power of 2 that is greater than or equal to the total number of possible values (101 in this case, for the range 0-100 inclusive). 
    # 2^1 = 2
    # 2^2 = 4
    # 2^3 = 8
    # 2^4 = 16
    # 2^5 = 32
    # 2^6 = 64
    # 2^7 = 128

class OutOfRangeError(Exception):
    def __init__(self, value):
        self.value = value

try:
    user_guess = int(input("Enter a number between 0 & 100 ---> "))
    if not (0 <= user_guess <= 100):
        raise OutOfRangeError(user_guess)
except ValueError:
    print("Please enter a number.\n")
except OutOfRangeError:
    print("Number must be between 0 & 100, inclusive.\n")

guesses, min, max = 0, 0, 100

while True:
    computer_guess = (min + max) // 2
    guesses+=1
    if computer_guess == user_guess:
        print(f"Excellent. The computer's guess {computer_guess} found your number {user_guess} in {guesses} guesses.")
        exit()
    elif computer_guess > user_guess:
        max = computer_guess
        print(f"The computer's guess {computer_guess} is too high. Current min is {min} & max is {max}.") 
    elif computer_guess < user_guess:
        min = computer_guess + 1
        print(f"The computer's guess {computer_guess} is too low. Current min is {min} & max is {max}.") 
    if guesses==10:
        break