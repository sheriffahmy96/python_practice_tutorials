# Create a program that asks the user for a number & then prints out a list of all the divisors of that number. 
# A divisor is a number that divides evenly into another number. 
# For e.g: 13 is a divisor of 26 because 26 / 13 has no remainder.


user_input = int(input('Enter a number:\n'))
print('\n')

for x in range(1,user_input + 1):
    if user_input % x == 0:
        print(x)