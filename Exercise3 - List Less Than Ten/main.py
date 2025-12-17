# Take a list & write a program that prints all elements of the list that are less than 5.

# Extras:
# (1) Instead of printing the elements one by one, make a new list that has all the elements less than 5 from this list in it & print out this new list.
# (2) Ask user for a number & return a list that contains only elements from the original list a that are smaller than that number given by the user.

user_list_of_nums = input("Enter a list of 6 random numbers seperated by a space:\n").split()
user_max_num = int(input("Enter a number and we'll return a list that contains numbers from your original list that are smaller than this number:\n"))

final_list = []

def nums_less_than_5():
    for num in user_list_of_nums:
        try:
            num = round(float(num))
            if num < user_max_num:
                final_list.append(num)
        except ValueError:
            pass 
    print(final_list)

nums_less_than_5()