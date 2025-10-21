import random

# Predefined list of words
words = ["python", "hangman", "computer", "program", "science"]

# Randomly choose one word
word = random.choice(words)
guessed_letters = []
attempts = 6

print("🎯 Welcome to Hangman!")
print("You have 6 chances to guess the word.\n")

# Create a display version of the word (underscores)
display_word = ["_" for _ in word]

# Main game loop
while attempts > 0 and "_" in display_word:
    print("Word:", " ".join(display_word))
    print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")
    print(f"Remaining attempts: {attempts}")
    
    guess = input("\nEnter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single valid letter.\n")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter!\n")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct guess!\n")
        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess
    else:
        print("❌ Wrong guess!\n")
        attempts -= 1

# End game
if "_" not in display_word:
    print(f"🎉 Congratulations! You guessed the word: {word}")
else:
    print(f"😞 Game Over! The word was: {word}")
