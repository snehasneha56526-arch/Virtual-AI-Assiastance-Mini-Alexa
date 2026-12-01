def recommend_activity():

    print("\nActivity Recommendation System")

    mood = input("How are you feeling? ").lower()

    if "happy" in mood:
        print("Recommendation: Try dancing or listening to music!")

    elif "sad" in mood:
        print("Recommendation: Take a walk or talk to a friend.")

    elif "tired" in mood:
        print("Recommendation: Take some rest and relax.")

    elif "bored" in mood:
        print("Recommendation: Try reading or playing a game.")

    else:
        print("Recommendation: Try a healthy and enjoyable activity!")


def perceptron_demo():

    print("\nSimple Perceptron Demonstration")

    weight1 = 1
    weight2 = 1
    bias = -1

    x1 = int(input("Enter first input (0 or 1): "))
    x2 = int(input("Enter second input (0 or 1): "))

    result = (x1 * weight1) + (x2 * weight2) + bias

    if result >= 0:
        output = 1
    else:
        output = 0

    print("Calculated output:", output)
    print("This is a simple perceptron-style threshold demonstration.")