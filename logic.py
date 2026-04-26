def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "Draw"

    if (
        (user_choice == "stone" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "stone") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        return "User"

    return "Computer"