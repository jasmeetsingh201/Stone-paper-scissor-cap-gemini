import random

def get_computer_choice():
    choices = ["stone", "paper", "scissors"]
    return random.choice(choices)


def get_user_choice():
    print("\nChoose:")
    print("1. Stone")
    print("2. Paper")
    print("3. Scissors")

    choice_map = {
        "1": "stone",
        "2": "paper",
        "3": "scissors"
    }

    user_input = input("Enter your choice: ")

    return choice_map.get(user_input, None)