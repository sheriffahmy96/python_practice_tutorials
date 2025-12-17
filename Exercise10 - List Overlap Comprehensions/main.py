# Take 2 lists & write a program that returns a list that contains only common elements between the lists (without duplicates). 
# Make sure your program randomly generates 2 lists of different sizes to test this.

#-------------------------------------------------------------------------------------------------------------------------------------------------------------

import random; print(sorted(set(sorted(random.sample(range(1, 101), random.randint(5, 15))) + sorted(random.sample(range(1, 101), random.randint(5, 15))))))

#-------------------------------------------------------------------------------------------------------------------------------------------------------------

# *** THE SECOND WAY I SOLVED IT:
# import random
# list_1, list_2 = [sorted(random.sample(range(1, 101), random.randint(5, 15))), sorted(random.sample(range(1, 101), random.randint(5, 15)))]
# print(list_1, '\n', list_2)
# print(sorted(set(list_1+list_2)))

#-------------------------------------------------------------------------------------------------------------------------------------------------------------

# *** THE FIRST WAY I SOLVED IT:
# import random
# list_1, list_2 = [], []

# for x in range(random.randint(5,15)):
#     list_1.append(random.randint(1,100))

# for x in range(random.randint(5,15)):
#     list_2.append(random.randint(1,100))

# list_1.sort()
# list_2.sort()

# print(list_1)
# print(list_2)
# print(set(list_1 + list_2))
#-------------------------------------------------------------------------------------------------------------------------------------------------------------
