import random

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

number_to_guess = random.randint(1, 100)
print(number_to_guess) 

guess = int(input("Enter your guess: "))
print(f"You guessed: {guess}")        