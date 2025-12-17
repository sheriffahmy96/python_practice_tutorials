# Add Error Validation for Exercise 9 
# I already had error validation, so instead, I refactored my code.

import random

class OutOfRange(Exception):
    pass

score = 0
guesses = 0

def compare_values(my_value, computer_value, guesses, score):
    if my_value == computer_value:
        print(f"    Congratulations! You guessed the right number, which is {user_input}.") 
        score += 1    
    elif my_value > computer_value:
        print("    Too high.")
    elif my_value < computer_value:
        print("    Too low.")  
    guesses += 1
    print(f"    Your current score is {score} out of {guesses} guesses.")
    return guesses, score

def play_again_fn():
        play_again = input(f"Do you want to play again? Enter 'Y' for yes or 'N' for no: ").lower()
        if play_again not in ['n','y']:
            return play_again_fn()
        return play_again

while True:
    computer_input = random.randint(1,9)
    user_input = input("Enter a number between 1 to 9 ---> ")
    try:
        user_input = int(user_input)

        if user_input > 9 or user_input < 1:
            raise OutOfRange()

        guesses, score = compare_values(user_input, computer_input, guesses, score)

        play_again = play_again_fn()
        if play_again == 'n':
            break  

    except ValueError:
        print("    Please enter a number!")
    except OutOfRange as e:
        print("    Please enter a number between 1 and 9.")