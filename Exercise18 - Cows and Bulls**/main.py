# Create a program that will play the “cows and bulls” game with the user. 
#   Randomly generate a 4-digit number. Ask the user to guess a 4-digit number. 
#   For every digit that the user guessed correctly in the correct place, they have a “cow”. 
#   For every digit the user guessed correctly in the wrong place is a “bull.” 
#   Every time the user makes a guess, tell them how many “cows” and “bulls” they have. 
#   Once the user guesses the correct number, the game is over. 
#   Keep track of the number of guesses the user makes throughout the game and tell the user at the end.

#  EXAMPLE:
#  Enter a number: 
#       >>> 1234
#       2 cows, 0 bulls
#       >>> 1256
#       1 cow, 1 bull

import random

class Not4Digits(Exception):
    pass

class InvalidRange(Exception):
    pass

def check_user_guess(value):
    int(value)
    if len(value) != 4: 
        raise Not4Digits()
    if int(value) not in range(1000,10000):
        raise InvalidRange()

if __name__ == '__main__':
    user_guesses = 0
    computer_random = str(random.randint(1000,9999))
    
    print(computer_random)

    while True:
        cows = 0 
        bulls = 0

        user_random = input("\nCan you guess the 4-digit number that the computer picked? Enter a 4-digit number between 1000-9999 --> ")
        
        try:
            user_guess = check_user_guess(user_random) #check if user input is valid OR trigger one of the messages from the except clause Exception classes below

            user_guesses += 1

            for i in range(len(user_random)):
                if user_random[i] == computer_random[i]:
                    cows += 1
                elif user_random[i] in computer_random:
                    bulls += 1

            print(f"cows {cows}, bulls {bulls}\n")

            if cows == 4:
                print(f"Congratulations! You guessed all 4 numbers {user_random}. It took you {user_guesses} guesses.") 
                exit()
            
            try_again = input("Do you want to try again? Enter 'Y' for YES or 'N' for NO --> ").lower()

            if try_again in ['no', 'n']:
                exit()

        except ValueError:
            print("Please enter numbers.")

        except Not4Digits:
            print("Please enter 4 digits.")

        except InvalidRange:
            print("Please enter a 4-digit number between 1000 and 9999.")