#  Take two lists & write a program that returns a list that contains only the elements that are common between the lists 
# (without duplicates). Make sure your program works on two lists of different sizes.

# Extras:
# (1) Randomly generate two lists to test this
# (2) Write this in one line of Python (don’t worry if you can’t figure this out at this point - we’ll get to it soon)

import random

min_set = random.randint(1, 100)
max_set = random.randint(min_set, min_set + 100)

random_set = {random.randint(min_set, max_set) for x in range(1, random.randint(5, 10)+1)}
random_set_2 = {random.randint(min_set, max_set) for x in range(1, random.randint(5, 10)+1)}

print(f"\nThe common numbers between both random lists {sorted(random_set)} & {sorted(random_set_2)} are:\n {sorted(random_set.intersection(random_set_2))}")