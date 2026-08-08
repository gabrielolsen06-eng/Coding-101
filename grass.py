import random

secret_number = random.randint(1, 100)
guess = input("Guess a number between 1-100: ")
guess = int(guess)

while True:
    if guess == secret_number:
        print("Congratulations! You guessed the secret number!")
        break
    elif guess < secret_number:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    guess = input("Guess a number between 1-100")
    guess = int(guess)