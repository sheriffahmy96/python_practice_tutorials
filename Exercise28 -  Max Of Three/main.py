# Implement a function that takes as input 3 variables, and returns the largest of the 3. 
# Do this without using the Python max() function!
# The goal of this exercise is to think about some internals that Python normally takes care of for us. 
# All you need is some variables and if statements!

from random import randint

def three_vars(x, y, z):
    value_list = [x, y, z]
    return value_list

value1, value2, value3 = randint(1,100), randint(1,100), randint(1,100)
print(three_vars(value1, value2, value3))

if value1 > value2 and value1 > value3:
    print(f"The greatest number is {value1}")
elif value2 > value1 and value2 > value3:
    print(f"The greatest number is {value2}")
else:
    print(f"The greatest number is {value3}")