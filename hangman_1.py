import random

# Predefined list of words
words = ["apple", "tiger", "chair", "robot", "pizza", "guitar", "mountain", "ocean", "computer", "flower", "sunshine", "rainbow", "butterfly", "elephant", "dolphin", "kangaroo", "strawberry", "volcano", "unicorn", "zebra", "coconut"]

# Select a random word
word = random.choice(words)

# Create hidden word display
guessed_word = ["_"] * len(word)

# Store guessed letters
guessed_letters = []

# Maximum wrong attempts
tries = 6

print("===== HANGMAN GAME =====")
print("Guess the word one letter at a time!")

# Main game loop
while tries > 0 and "_" in guessed_word:

    print("\nWord:", " ".join(guessed_word))
    print("Guessed Letters:", guessed_letters)
    print("Remaining Tries:", tries)

    # Take input from player
    guess = input("Enter a letter: ").lower()

    # Check input length
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only ONE letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    # Add guessed letter
    guessed_letters.append(guess)

    # Correct guess
    if guess in word:
        print("Correct Guess!")

        # Reveal correct letters
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess

    # Wrong guess
    else:
        print("Wrong Guess!")
        tries -= 1

# Game result
if "_" not in guessed_word:
    print("\n Congratulations! You guessed the word:", word)
else:
    print("\n Game Over! The word was:", word)