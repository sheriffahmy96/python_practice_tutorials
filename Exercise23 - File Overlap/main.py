# Find numbers from a list of numbers in 2 .txt files that are overlapping 
# https://www.practicepython.org/assets/primenumbers.txt has a list of all PRIME NUMBERS under 1000.
# https://www.practicepython.org/assets/happynumbers.txt has a list of HAPPY NUMBERS up to 1000.

import requests

response_prime = requests.get('https://www.practicepython.org/assets/primenumbers.txt')
response_happy = requests.get('https://www.practicepython.org/assets/happynumbers.txt') 
all_text = (response_prime.text + "\n" + response_happy.text).split()

set_happy_prime_numbers = set()
for line in all_text:
    line = int(line)
    if line not in set_happy_prime_numbers:
        set_happy_prime_numbers.add(line)

print(sorted(set_happy_prime_numbers))