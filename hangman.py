import random

words = ["apple", "python", "school", "computer", "coding"]

word = random.choice(words)
guessed = []
chances = 6

print("Welcome to Hangman Game!")

while chances > 0:
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter
        else:
            display += "_"

    print("\nWord:", display)

    if display == word:
        print("Congratulations! You Won.")
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed:
        print("You already entered this letter.")
        continue

    guessed.append(guess)

    if guess not in word:
        chances -= 1
        print("Wrong Guess!")
        print("Chances Left:", chances)

if chances == 0:
    print("Game Over!")
    print("Correct Word:", word)
