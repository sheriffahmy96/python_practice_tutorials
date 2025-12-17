# This exercise is Part 3 of 3 of the Hangman exercise series.
#   Only allow the user 6 guesses & tell user how many guesses they have left.
#   If the user guesses a letter they already guessed, don’t penalize them - let them guess again.
#   If the player wins or loses, let them start a new game.
#   Rather than telling the user "You have 4 incorrect guesses left", display some picture art for the Hangman.

from random import choice 
import string

with open('sowpods.txt', 'r') as f:
    lines = f.read().strip()
    word_list = lines.split()

class InvalidChoiceError(Exception):
    pass
class InvalidLetterError(Exception):
    pass

def start_game(word_list):
    hangman_word = list(choice(word_list))
    hangman_word_hidden = ('_ ' * len(hangman_word)).split()
    user_guesses = []
    HANGMAN_PICS  = ["""
  +---+
  |   |
      |
      |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
========="""]
    lives = 0
    return hangman_word, hangman_word_hidden, user_guesses, HANGMAN_PICS, lives
        
def play_game(hangman_word, hangman_word_hidden, user_guesses, HANGMAN_PICS, lives):
    user_guess = input(f"\n>>> Guess your letter for this word {' '.join(hangman_word_hidden)} ---> ").upper()
    try:
        if len(user_guess) != 1 or user_guess not in string.ascii_uppercase:
            raise InvalidLetterError
        elif user_guess not in user_guesses:
            user_guesses.append(user_guess)
            i=0
            for _ in hangman_word:
                if user_guess == _:
                    hangman_word_hidden[i] = user_guess
                i+=1
            if user_guess not in hangman_word:
                lives += 1
                print((f"INCORRECT! {HANGMAN_PICS[lives]}\n"))
                if lives == len(HANGMAN_PICS) - 1:
                    print(f"Sorry, you're dead! The correct word was {''.join(hangman_word)}")
                    return play_again()
            elif user_guess in hangman_word:
                print(f"CORRECT! {HANGMAN_PICS[lives]}\n")
                if '_' not in hangman_word_hidden:
                    print(f"Congratulations, you guessed the word {''.join(hangman_word_hidden)}.")
                    return play_again()
        else:
            print("You already guessed this letter. Try again.\n")
    except InvalidLetterError:
        print("Please enter 1 letter only.")
    return play_game(hangman_word, hangman_word_hidden, user_guesses, HANGMAN_PICS, lives)

def play_again():
    user_play_again = input("\n\nDo you want to play again? Enter 'Y' for yes or 'N' for no ---> ").lower()
    try:
        if user_play_again == 'n':
            exit()
        elif user_play_again == 'y':
            print('\n--------------------------------------NEW GAME-----------------------------------------')
            return start_game(word_list)
        else:
            raise InvalidChoiceError
    except InvalidChoiceError:
        print("Please enter 'Y' or 'N'.")
    return play_again()

print(">>> Welcome to Hangman!")
while True:
    hangman_word, hangman_word_hidden, user_guesses, HANGMAN_PICS, lives = start_game(word_list)
    hangman_word, hangman_word_hidden, user_guesses, HANGMAN_PICS, lives = play_game(hangman_word, hangman_word_hidden, user_guesses, HANGMAN_PICS, lives)