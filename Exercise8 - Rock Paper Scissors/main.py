# Make a two-player Rock-Paper-Scissors game. 
# Ask for player plays, compare them, print out a message of congratulations to the winner, & ask if the players want to start a new game.

import random
from enum import Enum

class EnumClass(Enum):
    ROCK = 1
    PAPER = 2
    SCISSORS = 3

while True:
    computer_input = random.randint(1,3)
    user_input = input("\nEnter 1 for Rock, 2 for Paper, or 3 for Scissors ---> ")
    try:
        user_input = int(user_input)

        if user_input == 'ROCK' and computer_input == 'SCISSORS':
            print(f"You chose {EnumClass(user_input).name} & computer chose {EnumClass(computer_input).name} ---> User wins")

        elif user_input == 'PAPER' and computer_input == 'ROCK':
            print(f"You chose {EnumClass(user_input).name} & computer chose {EnumClass(computer_input).name} ---> User wins")

        elif user_input == 'SCISSORS' and computer_input == 'PAPER':
            print(f"You chose {EnumClass(user_input).name} & computer chose {EnumClass(computer_input).name} ---> User wins")

        elif user_input == computer_input:
            print(f"You chose {EnumClass(user_input).name} & computer chose {EnumClass(computer_input).name} ---> Draw")

        else:
            print(f"You chose {EnumClass(user_input).name} & computer chose {EnumClass(computer_input).name} ---> Computer wins")
        
        new_user_input = input("\nDo you want to play again? Enter 'Y' for 'Yes' or 'N' for 'No' ---> ")
        if new_user_input.lower() == 'n':
            exit()
        print("\n-------------------------NEW GAME-------------------------")
    except ValueError:
        print("Please enter a number!")