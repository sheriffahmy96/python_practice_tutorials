# CHALLENGE #1 --> Print how many of each name there are in this https://www.practicepython.org/assets/nameslist.txt file. 
    # SIMPLEST METHOD INVOLVES NOT OPENING ANY FILE, just reading directly what's stored in memory. 
        # import requests
        # response = requests.get('https://www.practicepython.org/assets/nameslist.txt')
        # all_text = response.text
        # print(all_text)

import requests, os
if not os.path.exists('nameslist.txt'):
    response = requests.get('https://www.practicepython.org/assets/nameslist.txt') #Download file content from internet into computer's RAM; stored temporarily in response object
    with open('nameslist.txt', 'w') as write_file: #Saves content from RAM into hard drive
        write_file.write(response.text)
dict = {}
with open('nameslist.txt', 'r') as read_file: # Read file & begin string parsing
    for line in read_file:
        name = line.strip()
        if name in dict:
            dict[name] += 1
        if name not in dict:
            dict[name] = 1
print(dict)

# CHALLENGE #2 --> Count how many of each “category” of each image exists using STRING PARSING in https://www.practicepython.org/assets/Training_01.txt
import requests, os

if not os.path.exists('Training_01.txt'):
    response = requests.get('https://www.practicepython.org/assets/Training_01.txt')
    with open('Training_01.txt', 'w') as write_file:
        write_file.write(response.text)

dict={}
with open('Training_01.txt', 'r') as read_file:
    for line in read_file:
        category = line.strip()
        category = category[3:-25]  
        if category in dict:
            dict[category] = dict[category]+1
        if category not in dict:
            dict[category] = dict.get(category,1)
print('\n', dict)