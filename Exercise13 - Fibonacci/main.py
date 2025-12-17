# Write a program that asks the user how many Fibonnaci numbers to generate & then generates them. 
# Take this opportunity to think about how you can use functions. 
# Make sure to ask the user to enter the number of numbers in the sequence to generate.
# Fibonnaci is a sequence of numbers where the next number in the sequence is the sum of the previous 2 numbers (1, 1, 2, 3, 5, 8, 13, …)

n = int(input("How many numbers do you want to generate for a Fibonacci sequence? ---> "))

fibonacci_list = []

def fibonacci(n):
    if n==1:
        fibonacci_list.append(1)
    elif n==2:
        for x in range(n):
            fibonacci(1)
    elif n>=3:
        fibonacci(2)
        for x in range(n-2):
            fibonacci_list.append(fibonacci_list[-1] + fibonacci_list[-2])
    return fibonacci_list

print(fibonacci(n))