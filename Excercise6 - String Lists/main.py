# Ask the user for a string and print out whether this string is a palindrome or not. 
# A palindrome is a string that reads the same forwards and backwards.

user_input = input("Enter any string and I will determine if the characters enters is a palindrome or not:\n")

if user_input[-1::-1] == user_input:
    print(f"The word {user_input} IS a palindrome.")
else:
    print(f"The word {user_input} is NOT a palindrome.")