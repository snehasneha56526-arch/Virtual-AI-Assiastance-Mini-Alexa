import random


def play_guessing_game():

    print("\nWelcome to the Number Guessing Game!")
    print("I have selected a number between 1 and 10.")

    secret_number = random.randint(1, 10)
    attempts = 3

    while attempts > 0:

        try:
            guess = int(input("Enter your guess: "))

            if guess == secret_number:
                print("Congratulations! You guessed correctly!")
                return

            elif guess < secret_number:
                print("Your guess is too low!")

            else:
                print("Your guess is too high!")

            attempts -= 1
            print("Attempts remaining:", attempts)

        except ValueError:
            print("Please enter a valid number.")

    print("Game over!")
    print("The correct number was:", secret_number)
