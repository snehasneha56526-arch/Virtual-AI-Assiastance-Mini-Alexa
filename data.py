import random


quotes = [
    "Believe in yourself and never give up!",
    "Every day is a new opportunity.",
    "Success comes from hard work and consistency.",
    "Dream big and work hard."
]


jokes = [
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why was the math book sad? Because it had too many problems!",
    "What do computers eat? Microchips!"
]


facts = [
    "The first computer programmer was Ada Lovelace.",
    "Python was created by Guido van Rossum.",
    "The internet connects millions of computers worldwide.",
    "AI stands for Artificial Intelligence."
]


def show_quote():
    print("\nMotivational Quote:")
    print(random.choice(quotes))


def show_joke():
    print("\nHere's a joke:")
    print(random.choice(jokes))


def show_fact():
    print("\nDid you know?")
    print(random.choice(facts))
