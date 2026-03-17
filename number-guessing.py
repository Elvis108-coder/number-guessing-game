import random

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

number_to_guess = random.randint(1, 100)
print(number_to_guess) # temporary, just to test

attempts = 0
max_attempts = 10

while attempts < max_attempts:
    remaining = max_attempts - attempts
    print(f"You have {remaining} attempts remaining.")
    
    guess = int(input("Enter your guess: "))
    print(f"You guessed: {guess}")
    
    attempts += 1

    if guess < number_to_guess:
        print("Too low! Try again.")
    elif guess > number_to_guess:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You guessed it in {attempts} attempts!")
        break

if attempts == max_attempts and guess != number_to_guess:
    print(f"Game over! The number was {number_to_guess}.")