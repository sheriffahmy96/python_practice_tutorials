# This exercise is Part 1 of 4 of the birthday data exercise series. 
# Create a dictionary (in your file) of names & birthdays. 
# When you run your program it should ask the user to enter a name & return the birthday of that person back to them.

import textwrap

birthday_dictionary = {'Albert Einstein': '03/14/1879', 'Benjamin Franklin': '01/17/1706', 'Ada Lovelace': 'December 10, 1815'}

while True:
    try:
        user_input = textwrap.dedent(input(">>> Welcome to the birthday dictionary. We know the birthdays of:\nAlbert Einstein\n" \
        "Benjamin Franklin\nAda Lovelace\n>>> Who's birthday do you want to look up? ---> ").title().strip())

        user_input = user_input.split()
        user_input = " ".join(user_input)

        print(f"\n{user_input}'s birthday is {birthday_dictionary[user_input]}.")
        exit()
    except KeyError:
        print("\nPlease correctly enter the names for folks listed in our birthday dictionary.\n")