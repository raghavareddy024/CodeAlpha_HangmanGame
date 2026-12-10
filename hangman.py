import random

words = ["apple", "tiger", "python", "mango", "laptop"]

word = random.choice(words)

hidden_word = ["_"] * len(word)
guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("Welcome to hangman_game")

while "_" in hidden_word and wrong_guesses < max_attempts:

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter!")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)
    if guess in word:
        print("Correct guess!")

        for i in range(len(word)):
            if word[i] == guess:
                hidden_word[i] = guess
    else:
        wrong_guesses += 1
        print("Wrong guess!")
        print("Remaining attempts:", max_attempts - wrong_guesses)

    print(" ".join(hidden_word))

if "_" not in hidden_word:
    print("Congratulations! You guessed the word!")
else:
    print("Game over! You ran out of attempts.")
    print("The correct word was:", word)