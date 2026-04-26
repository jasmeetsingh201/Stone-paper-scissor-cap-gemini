from game.logic import determine_winner
from game.utils import get_computer_choice, get_user_choice


def play_game():
    user_choice = get_user_choice()

    if not user_choice:
        print("Invalid choice. Try again.")
        return

    computer_choice = get_computer_choice()

    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    result = determine_winner(user_choice, computer_choice)

    if result == "Draw":
        print("It's a draw!")
    elif result == "User":
        print("You win!")
    else:
        print("Computer wins!")


def main_menu():
    while True:
        print("\n==== Stone Paper Scissors ====")
        print("1. Play Game")
        print("2. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            play_game()
        elif choice == "2":
            print("Exiting game. Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main_menu()