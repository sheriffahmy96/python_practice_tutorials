# Write a function that takes an ordered list of numbers & another number. It decides whether the given number is inside the list & returns (then prints) a boolean.

# EXTRAS ----> Try to use BINARY SEARCH, which is WAY MORE efficient for LARGE LISTS. 
#              It has O(log n) time complexity compared to O(n) for linear search. 
#              It works by repeatedly dividing the search space in half since the list is sorted.

# METHOD 1 (HARD) ----------> WITHOUT USING BINARY SEARCH:
import random
def binary_search(sorted_list, target):
    """Binary search algorithm to find target in sorted list"""
    left = 0 
    right = len(computer_random_list) - 1

    while left <= right:
        mid = (left + right) // 2

        if sorted_list[mid] == target: 
            return True
        elif sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return False

def ordered_list_of_numbers(random_list, random_number):
    if binary_search(computer_random_list, computer_random_number):
        print(True)
    else:
        print(False)

computer_random_number = random.randint(1,9)
print(computer_random_number)

computer_random_list = sorted(list(random.randint(1,9) for x in range (4)))
print(computer_random_list)

ordered_list_of_numbers(computer_random_list, computer_random_number)

# METHOD 1 (EASY) ----------> WITHOUT USING BINARY SEARCH:
# import random
# def ordered_list_of_numbers(random_list, random_number):
#     if random_number in random_list:
#         print(True)
#     else:
#         print(False)
# computer_random_number = random.randint(1,9)
# print(computer_random_number)
# computer_random_list = sorted(list(random.randint(1,9) for x in range (4)))
# print(computer_random_list)
# ordered_list_of_numbers(computer_random_list, computer_random_number)