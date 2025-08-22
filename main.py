import random

# قائمة كلمات للاختيار منها
words = ["python", "hangman", "developer", "programming", "artificial", "intelligence"]

# اختيار كلمة عشوائية
word = random.choice(words).lower()
guessed_word = ["_"] * len(word)
attempts = 6  # عدد المحاولات

print("Welcome to Hangman Game!")
print("Try to guess the word.")

while attempts > 0 and "_" in guessed_word:
    print("\nWord: ", " ".join(guessed_word))
    print(f"Attempts left: {attempts}")
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter only.")
        continue

    if guess in word:
        for i, letter in enumerate(word):
            if letter == guess:
                guessed_word[i] = guess
        print(f"Good job! '{guess}' is in the word.")
    else:
        attempts -= 1
        print(f"Sorry, '{guess}' is not in the word.")

if "_" not in guessed_word:
    print("\n🎉 Congratulations! You guessed the word:", word)
else:
    print("\n💀 Game Over! The word was:", word)