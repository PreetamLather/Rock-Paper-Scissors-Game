# game.py - stone paper scissors logic

import random


def get_computer_choice():
    choices = ["stone", "paper", "scissors"]
    return random.choice(choices)


def check_winner(user, computer):
    if user == computer:
        return "draw"
    elif (user == "stone" and computer == "scissors") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissors" and computer == "paper"):
        return "user"
    else:
        return "computer"


def play():
    print("\n--- Stone Paper Scissors ---")
    print("Options: stone / paper / scissors")

    user_choice = input("Enter your choice: ").lower()

    if user_choice not in ["stone", "paper", "scissors"]:
        print("Invalid choice! Please enter stone, paper or scissors.")
        return

    comp_choice = get_computer_choice()
    print("Computer chose:", comp_choice)

    result = check_winner(user_choice, comp_choice)

    if result == "draw":
        print("It's a Draw!")
    elif result == "user":
        print("You Win!")
    else:
        print("Computer Wins!")
