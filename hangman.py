import random

# Step 1: Predefined list of words
words = ["python", "data", "science", "hangman", "coding"]

# Randomly choose a word
secret_word = random.choice(words)

print("Secret word selected!")  # Just to test this step

guessed_letters = []                  # Store guessed letters
attempts_left = 6                     # Max wrong guesses
display_word = ["_"] * len(secret_word)  # Underscores for hidden word

print("Welcome to Hangman!")
print("Guess the word:", " ".join(display_word))
while attempts_left > 0 and "_" in display_word:
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # If guess is correct
    if guess in secret_word:
        print("Good guess!")
        for i, letter in enumerate(secret_word):
             if letter == guess:
                display_word[i] = guess
    else:
        attempts_left -= 1
        print(f"Wrong guess! Attempts left: {attempts_left}")

    print("Current word:", " ".join(display_word))
    if "_" not in display_word:
     print("🎉 Congratulations! You guessed the word:", secret_word)
else:
    print("❌ Out of attempts! The word was:", secret_word)

