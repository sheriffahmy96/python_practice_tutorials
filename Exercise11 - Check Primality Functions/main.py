# Ask the user for a number and determine whether the number is prime or not. 

while True:
    try:
        user_input = int(input("I can determine if any positive integer is a prime number or not. Give me any number ---> "))

        if user_input <= 0:
            raise ValueError()
        
        prime_number = True

        for x in range(2, (round(user_input/2)+1)):
            if user_input % x == 0:
                prime_number = False

        if prime_number == True:
            print(f"    {user_input} is a prime number.")
        else:
            print(f"    {user_input} is NOT prime number.")
        
    except ValueError:
        print("    Please enter a positive integer.")

    end = input("\nWould you like to continue? Type 'Y' for yes or 'N' for no: ").lower()

    while end not in ('y', 'n'):
        end = input("Please enter 'Y' or 'N' >  ").lower()

    if end == 'n':
        exit()

