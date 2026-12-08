#Hangman Game
import random
words = ["Chirag", "Mahir", "Abhishek", "Rahul"]
word = random.choice(words).lower()
totalattempt = 10
guessed = []
attempt = 0
while attempt < totalattempt:
    letter = input("Enter a letter: ").lower()
    if len(letter) != 1 or not letter.isalpha():
        print("Enter only one alphabet!")
        continue
    if letter in guessed:
        print("You already guessed this letter!")
        continue
    guessed.append(letter)
    if letter not in word:
        attempt += 1
        print("Wrong guess!")
    for l in word:
        if l in guessed:
            print(l, end=" ")
        else:
            print("_", end=" ")    
    print(f"\nRemaining attempts: {totalattempt - attempt}")
    if all(letter in guessed for letter in word):
        print("You win!")
        break
else:
    print("You lose!")
    print("The word was:", word)
