import random

# Step 1: Words and hints
words = {
    "python": "A popular programming language",
    "hangman": "The game you are playing now",
    "computer": "An electronic device you are using",
    "elephant": "The largest land animal",
    "guitar": "A musical instrument with strings"
}

# Step 2: Choose a random word
word, hint = random.choice(list(words.items()))
guessed = ["_"] * len(word)   # underscores for letters
attempts = 6                  # number of wrong guesses allowed
used_letters = []

# Step 3: Hangman visuals
stages = [
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
        ===
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
        ===
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
        ===
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
        ===
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
        ===
    """,
    """
     -----
     |   |
     O   |
         |
         |
        ===
    """,
    """
     -----
     |   |
         |
         |
         |
        ===
    """
]

# Step 4: Game loop
print("Welcome to Hangman!")
print(f"Hint: {hint}")

while attempts > 0 and "_" in guessed:
    print("\nWord:", " ".join(guessed))
    print(stages[6 - attempts])   # show current stage
    guess = input("Guess a letter: ").lower()

    if guess in used_letters:
        print("You already guessed that!")
        continue

    used_letters.append(guess)

    if guess in word:
        for i, letter in enumerate(word):
            if letter == guess:
                guessed[i] = guess
        print("Good guess!")
    else:
        attempts -= 1
        print("Wrong guess! Attempts left:", attempts)

# Step 5: End of game
if "_" not in guessed:
    print("\n🎉 Congratulations! You guessed the word:", word)
else:
    print("\n💀 Game Over! The word was:", word)
