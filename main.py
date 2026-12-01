# Project: Virtual AI Assistant (Mini Alexa)

import datetime
from data import show_quote, show_joke, show_fact
from game import play_guessing_game
from rule_based import recommend_activity, perceptron_demo

def start_assistant():
    print("*********************************")
    print("          MINI ALEXA")
    print("*********************************")

    name = input("Hello! What is your name? ")
    print(f"Nice to meet you, {name}!")

    while True:
        command = input("\nHow can I help you? ").lower().strip()

        if command == "hello":
            print(f"Hello, {name}! How are you?")

        elif command == "help":
          print("\n========== MINI ALEXA HELP ==========")
          print("hello      - Greet the assistant")
          print("date       - Show today's date")
          print("time       - Show current time")
          print("calculate / calculator - Perform calculations")
          print("quote      - Get a motivational quote")
          print("joke       - Hear a random joke")
          print("fact       - Learn an interesting fact")
          print("game       - Play number guessing game")
          print("recommend  - Get an activity recommendation")
          print("perceptron - Try a simple artificial neuron")
          print("help       - Display all commands")
          print("exit       - Close the assistant")
          print("====================================")


        elif command == "date":
            today = datetime.datetime.now().date()
            print(f"Today's date is {today}")

        elif command == "time":
            current_time = datetime.datetime.now().strftime("%I:%M:%S %p")
            print(f"The current time is {current_time}")


        elif command in ("calculate", "calculator"):
            calculator()

        elif command == "quote":
          print(show_quote())

        elif command == "joke":
          print(show_joke())

        elif command == "fact":
          print(show_fact())

        elif command == "game":play_guessing_game()

        elif command == "recommend":
            recommend_activity()

        elif command == "perceptron":
            perceptron_demo()


        elif command == "exit" or command == "quit":
          print(f"Goodbye, {name}! Have a great day!")
          break 
        
        else:
            print("Sorry, I don't understand that command.")

def calculator():
    try:
        num1 = float(input("Enter the first number: "))
        operator = input("Enter operator (+, -, *, /): ").strip()
        num2 = float(input("Enter the second number: "))

        if operator == "+":
            result = num1 + num2

        elif operator == "-":
            result = num1 - num2

        elif operator == "*":
            result = num1 * num2

        elif operator == "/":
            if num2 == 0:
                print("I can't divide by zero!")
                return
            result = num1 / num2

        else:
            print("Invalid operator!")
            return

        print(f"The result is {result}")

    except ValueError:
        print("Please enter valid numbers.")

        




start_assistant()
