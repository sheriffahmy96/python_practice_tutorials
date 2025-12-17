# Write a program that takes a list of numbers & makes a new list of only the first and last elements of the given list. 
# For practice, write this code inside a function.

user_input = list(input("Give me a list of numbers seperated by 1 space ---> ").split())

integer_user_input, new_integer_list = [], []

def program():
    for x in user_input:
        try:
            x = int(x)
            integer_user_input.append(x)
    
        except ValueError as e:
            print("Please enter numbers.")
            return

    new_integer_list.append(integer_user_input[0])
    new_integer_list.append(integer_user_input[-1])
    print(new_integer_list)

program()