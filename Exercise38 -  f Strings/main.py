# Create a program that asks the user to enter their name & age. 
# Using f-strings, print a message telling them what year they'll turn 100.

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