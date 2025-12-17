# Implement the same exercise as 'Exercise 38 - f Strings', except use the built-in Python datetime library to make the code 
# you write work during every year, not just the one we are currently in.

from datetime import datetime
import string

class InvalidNameError(Exception):
    pass

while True:
    try:
        user_name = input("Enter your name --> ").capitalize()
        for _ in user_name:
            if _ not in string.ascii_letters:
                raise InvalidNameError
        user_age = int(input("Enter your age --> "))

        print(f"{user_name}, you will turn 100 years old in {(datetime.now().year - user_age) + 100}.")
        exit()
    except ValueError:
        print("Please enter a number for your age.\n")
    except InvalidNameError:
        print("Please enter a valid name using letters only.\n")