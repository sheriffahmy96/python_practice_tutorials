# Write a password generator in Python. 
# Passwords should be random, generating a new password every time the user asks for a new password. 

# Ask the user how strong they want their password to be. For weak passwords, pick a word or 2 from a list.
# Be creative with how you generate passwords - strong passwords have a mix of lowercase letters, uppercase letters, numbers & symbols. 

# Include your run-time code in a main method.

import random

symbols = ['!','@','#','$','%','^','&','*','?']
numbers = ['1','2','3','4','5','6','7','8','9','0']
word_list = ['bananas', 'apples', 'juice', 'ball', 'water', 'beach', 'cap', 'naragansett', 'umbrella','lumber']
password = ''
if __name__ == '__main__':
    while True:
        try:
            user_input = int(input("How strong do you want your password to be? Enter 1 for 'strong' or 2 for 'weak' --> "))
            if user_input == 1:                                
                # strong passwords have a mix of lowercase letters, uppercase letters, numbers, and symbols.
                password = ''.join(random.sample(word_list,2))
                password += ''.join(random.choice(numbers))
                password += ''.join(random.choice(symbols))
                password = password.capitalize()
                print(password)
                exit()
            elif user_input == 2:
                # For weak passwords, pick a word or two from a list.
                password = ''.join(random.sample(word_list,2))
                print(password)
                exit()
            else:
                print("Please enter the number 1 or 2!\n")
        except ValueError:
            print("Please enter a number!")