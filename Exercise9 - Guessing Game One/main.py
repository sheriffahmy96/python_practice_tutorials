# *** MAKE CODE IMPROVEMENTS FROM LINE 41

# Generate a random number between 1 & 9 (including 1 & 9). 
# Ask the user to guess the number, then tell them whether they guessed too low, too high, or exactly right. 
# Keep the game going until the user types “exit”
# Keep track of how many guesses the user has taken, and when the game ends, print this out.

import random

score = 0
guesses = 0

class OutOfRange(Exception):
    pass

while True:
    computer_input = random.randint(1,9)
    user_input = input("Enter a number between 1 to 9 ---> ")
    try:
        user_input = int(user_input)

        if user_input > 9 or user_input < 1:
            raise OutOfRange()

        elif user_input == computer_input:
            print(f"    Congratulations! You guessed the right number, which is {user_input}.") 
            score += 1
            guesses += 1
        
        elif user_input < computer_input:
            print("    Too low.")
            guesses += 1

        elif user_input > computer_input:
            print("    Too high.")
            guesses += 1
        
        if guesses > 0:
            current_score = print(f"    Your current score is {score} out of {guesses} guesses.")

        play_again = input(f"Do you want to play again? Enter 'Y' for yes or 'N' for no: ")

        while play_again.lower() != 'n' and play_again.lower() != 'y':
            true_selection = input("     Please enter 'Y' for yes or 'N' for no: ")

            if true_selection.lower() == 'n' or true_selection.lower() == 'y':
                play_again = true_selection
                break 

            else:
                play_again = true_selection

        if play_again.lower() == 'n':
            break 
            
        elif play_again.lower() == 'y':
            continue

    except ValueError:
        print("    Please enter a number!")
    
    except OutOfRange as e:
        print("    Please enter a number between 1 and 9.")