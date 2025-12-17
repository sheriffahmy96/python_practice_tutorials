# Ask the user for a number. Depending on whether the number is even or odd, print out an appropriate message to the user. 

# Extras:
# (1) If the number is a multiple of 4, print out a different message.
# (2) Ask the user for two numbers: one number to check (call it num) and one number to divide by (check). If check divides evenly into num, tell that to the user. 
#     If not, print a different appropriate message.

num = int(input("Enter a number:\n"))

if num % 2 == 0:
    print(f"{num} is an an even number.")
if num % 2 != 0:
    print(f"{num} is an an odd number.")
if num % 4 == 0:
    print(f"{num} is also a multiple of 4.")

check = int(input("Enter another number. We'll check if there's a remainder when dividing your first number by this second one:\n"))

if num % check == 0:
    print(f"There is no remainder between your numbers {num} & {check}:")
else:
    print(f"There is a remainder of {num%check} between your numbers {num} & {check}.")