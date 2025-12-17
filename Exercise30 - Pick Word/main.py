# This exercise is Part 1 of 3 of the Hangman exercise series.
# Download http://norvig.com/ngrams/sowpods.txt & save it in the same directory as your Python code.
# Write a function that picks a random word from it (each line in the file contains a single word).

from random import choice 

with open('sowpods.txt', 'r') as f:
    lines = f.read().strip()
    word_list = lines.split()

random_word = choice(word_list)
print(random_word)