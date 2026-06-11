import random

words = ["apple", "ocean", "volcano", "unicorn", "zebra", "coconut"]

word = random.choice(words)

guessed_word = ["_"] * len(word)

guessed_letters = []

tries = 6

print("===== HANGMAN GAME =====")
print("Guess the word one letter at a time!")


while tries > 0 and "_" in guessed_word:

    print("\nWord:", " ".join(guessed_word))
    print("Guessed Letters:", guessed_letters)
    print("Remaining Tries:", tries)

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only ONE letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct Guess!")

        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess

    else:
        print("Wrong Guess!")
        tries -= 1

if "_" not in guessed_word:
    print("\n Congratulations! You guessed the word:", word)
else:
    print("\n Game Over! The word was:", word)
