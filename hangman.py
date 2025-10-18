# Python Program to illustrate Hangman Game
import random

# List of words
someWords = '''apple banana mango strawberry grape'''.split()

# Randomly choose a secret word
word = random.choice(someWords)

if __name__ == '__main__':
    print('Guess the word! HINT: It is a fruit.')

    # Display blanks for each letter
    for i in word:
        print('_', end=' ')
    print()

    letterGuessed = ''
    chances = 6  # Limit incorrect guesses
    incorrect_guesses = 0
    won = False

    try:
        while incorrect_guesses < 6:
            print(f"\nIncorrect guesses left: {6 - incorrect_guesses}")
            guess = input('Enter a letter to guess: ').lower()

            # Input validation
            if not guess.isalpha():
                print('Enter only a LETTER.')
                continue
            elif len(guess) > 1:
                print('Enter only a SINGLE letter.')
                continue
            elif guess in letterGuessed:
                print('You already guessed that letter.')
                continue

            # Add guess to the list of guessed letters
            letterGuessed += guess

            # Check if the guessed letter is in the word
            if guess in word:
                print(f" Good guess! '{guess}' is in the word.")
            else:
                print(f" Sorry! '{guess}' is NOT in the word.")
                incorrect_guesses += 1

            # Print the current state of the word
            display = ''
            for char in word:
                if char in letterGuessed:
                    display += char + ' '
                else:
                    display += '_ '

            print(display.strip())

            # Check win condition
            if all(char in letterGuessed for char in word):
                print(f"\n🎉 Congratulations! You guessed the word: {word}")
                won = True
                break

        # If user lost
        if not won:
            print(f"\n You lost! The word was: {word}")

    except KeyboardInterrupt:
        print('\nBye! Try again.')
        exit()
