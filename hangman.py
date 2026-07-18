"""
=====================================================
   HANGMAN GAME  -  Python Console Edition
=====================================================
Goal      : Guess the hidden word one letter at a time.
Concepts  : random, while loop, if-else, strings, lists
Rules     : 6 incorrect guesses allowed before game over.
=====================================================
"""

import random

# ---------------------------------------------------------
# 1. WORD BANK  (list -> concept: lists)
# ---------------------------------------------------------
WORD_BANK = ["python", "hangman", "computer", "keyboard", "function"]

MAX_WRONG_GUESSES = 6

# ---------------------------------------------------------
# 2. HANGMAN ASCII ART STAGES (0 wrong -> 6 wrong)
# ---------------------------------------------------------
HANGMAN_STAGES = [
    """
       ------
       |    |
       |
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    ---------
    """,
]


def print_banner():
    """Prints a professional-looking title banner."""
    print("=" * 55)
    print("           WELCOME TO PYTHON HANGMAN")
    print("=" * 55)
    print("Guess the word before the drawing is complete!")
    print(f"You are allowed a maximum of {MAX_WRONG_GUESSES} wrong guesses.\n")


def choose_word():
    """Randomly selects one word from the word bank."""
    return random.choice(WORD_BANK)


def display_progress(word, guessed_letters):
    """Builds the current display string, e.g.  p _ t h _ n"""
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()


def get_valid_guess(guessed_letters):
    """
    Keeps asking the player until a valid, new, single
    alphabet letter is entered (input validation).
    """
    while True:
        guess = input("Enter your guess (a single letter): ").lower().strip()

        if len(guess) != 1:
            print(">> Please enter exactly ONE letter.\n")
        elif not guess.isalpha():
            print(">> Only alphabet letters are allowed.\n")
        elif guess in guessed_letters:
            print(f">> You already guessed '{guess}'. Try a different letter.\n")
        else:
            return guess


def play_hangman():
    word = choose_word()
    guessed_letters = []
    wrong_guesses = 0

    print_banner()

    while True:
        print(HANGMAN_STAGES[wrong_guesses])
        print("Word: ", display_progress(word, guessed_letters))
        print(f"Wrong guesses left: {MAX_WRONG_GUESSES - wrong_guesses}")
        if guessed_letters:
            print("Letters guessed so far:", ", ".join(sorted(guessed_letters)))
        print("-" * 55)

        guess = get_valid_guess(guessed_letters)
        guessed_letters.append(guess)

        if guess in word:
            print(f"\n Nice! '{guess}' is in the word.\n")
        else:
            wrong_guesses += 1
            print(f"\n Oops! '{guess}' is not in the word.\n")

        # --- Win condition ---
        if all(letter in guessed_letters for letter in word):
            print(HANGMAN_STAGES[wrong_guesses])
            print("=" * 55)
            print(f" YOU WIN! The word was: '{word}'")
            print("=" * 55)
            break

        # --- Lose condition ---
        if wrong_guesses == MAX_WRONG_GUESSES:
            print(HANGMAN_STAGES[wrong_guesses])
            print("=" * 55)
            print(f" GAME OVER! You've been hanged.")
            print(f" The word was: '{word}'")
            print("=" * 55)
            break


def main():
    play_again = "y"
    while play_again == "y":
        play_hangman()
        play_again = input("\nPlay again? (y/n): ").lower().strip()
    print("\nThanks for playing Python Hangman! Goodbye. \n")


if __name__ == "__main__":
    main()
