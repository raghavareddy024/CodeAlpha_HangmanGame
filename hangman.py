import random
words = ["apple", "tiger", "python", "mango", "laptop"]
word = random.choice(words)
hidden_word = "_" * len(word)
print("welcome to hangman_game")
print(hidden_word)