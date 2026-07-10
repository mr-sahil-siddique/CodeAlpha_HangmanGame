"""
CodeAlpha Python Internship - Task 1: Hangman Game
A simple text-based Hangman game.
"""

import random

# Predefined list of words for the game
WORDS = ["python", "hangman", "internship", "developer", "coding"]

MAX_WRONG_GUESSES = 6


def choose_word():
    return random.choice(WORDS)


def display_word(word, guessed_letters):
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)


def play_hangman():
    word = choose_word()
    guessed_letters = set()
    wrong_guesses = 0

    print("=" * 40)
    print("       WELCOME TO HANGMAN GAME")
    print("=" * 40)
    print(f"You have {MAX_WRONG_GUESSES} incorrect guesses allowed.\n")

    while wrong_guesses < MAX_WRONG_GUESSES:
        print("Word: " + display_word(word, guessed_letters))
        print(f"Wrong guesses: {wrong_guesses}/{MAX_WRONG_GUESSES}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")

        guess = input("Guess a letter: ").lower().strip()

        # Basic input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.\n")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.\n")
            continue

        guessed_letters.add(guess)

        if guess in word:
            print("Correct guess!\n")
        else:
            wrong_guesses += 1
            print(f"Wrong guess! ({wrong_guesses}/{MAX_WRONG_GUESSES})\n")

        # Check win condition
        if all(letter in guessed_letters for letter in word):
            print("=" * 40)
            print(f"Congratulations! You guessed the word: {word}")
            print("=" * 40)
            return

    # Loss condition
    print("=" * 40)
    print(f"You lost! The word was: {word}")
    print("=" * 40)


if __name__ == "__main__":
    while True:
        play_hangman()
        again = input("\nDo you want to play again? (y/n): ").lower().strip()
        if again != "y":
            print("Thanks for playing! Goodbye.")
            break
