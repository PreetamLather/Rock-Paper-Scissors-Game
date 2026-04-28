# menu.py - menu for stone paper scissors game

from games import game


def show_menu():
    print("\n====== STONE PAPER SCISSORS ======")
    print("1. Play Game")
    print("2. Exit")
    print("==================================")


def run():
    print("Welcome to Stone Paper Scissors!")

    while True:
        show_menu()
        ch = input("Enter your choice: ")

        if ch == "1":
            game.play()

        elif ch == "2":
            print("Thanks for playing! Bye!")
            break

        else:
            print("Invalid choice. Try again.")
