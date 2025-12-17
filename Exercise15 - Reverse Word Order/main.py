# Write a program using functions that asks the user for a long string containing multiple words.
# Print back to the user the same string, except with the words in backwards order. 
# For example, say I type the string "My name is Michele", return "Michele is name My"

### METHOD 1: My first attempt
def string_func(x):
    y=[]
    n=-1
    for _ in range(len(x)):
        y.append(x[n])
        n -= 1
    y = " ".join(y)
    print(y)
user_input = input("METHOD 1: Give me any sentence and I will write it backwards ---> ").split()
string_func(user_input)


### METHOD 2: Second attempt
def string_func_2(x):
    print(" ".join(x[::-1]))
user_input_2 = input("\nMETHOD 2: Give me any sentence and I will write it backwards ---> ").split()
string_func_2(user_input_2)


### METHOD 3: Third attempt using built-in reverse function
def string_func_3(x):
    x.reverse()
    print(" ".join(x))
user_input_3 = input(f"\nMETHOD 3: Give me any sentence and I will write it backwards ---> ").split()
string_func_3(user_input_3)


### METHOD 4: Fourth attempt using built-in reversed function
def string_func_4(x):
    print(" ".join(reversed(x)))
user_input_4 = input("\nMETHOD 4: Give me any sentence and I will write it backwards ---> ").split()
string_func_4(user_input_4)