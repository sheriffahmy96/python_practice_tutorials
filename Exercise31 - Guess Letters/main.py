# This exercise is Part 2 of 3 of the Hangman exercise series. 
# Ask player to guess a letter & display letters guessed correctly in the clue word. 
# Players can guess infinite # times until they get the word (actual game allows 6 wrong guesses only).
# Keep track of guessed letters & display a different message if player guesses the same letter again. 

from random import choice 

with open('sowpods.txt', 'r') as f:
    lines = f.read().strip()
    word_list = lines.split()

print(">>> Welcome to Hangman!")

hangman_word = list(choice(word_list))

hangman_word_hidden = ('_ ' * len(hangman_word)).split()

user_guesses = []
while True:
    user_guess = input(f">>> Guess your letter for this word {'_ ' * len(hangman_word)} ---> ").upper()

    if user_guess not in user_guesses:
        user_guesses.append(user_guess)

        i=0
        for _ in hangman_word:
            if user_guess == _:
                hangman_word_hidden[i] = user_guess
            i+=1

        if user_guess not in hangman_word:
            print((f"Incorrect! {' '.join(hangman_word_hidden)}.\n"))
        elif user_guess in hangman_word:
            print(f"Correct! {' '.join(hangman_word_hidden)}.\n")
            
        if '_' not in hangman_word_hidden:
            print(f"Congratulations, you guessed the word ---> {''.join(hangman_word_hidden)}.")
            exit()

    else:
        print("You already guessed this letter. Try again.\n")