choices = ["rock", "paper", "scissors"]


def get_user_move():
    while True:
        print("\nChoose one:")
        print("1. Rock")
        print("2. Paper")
        print("3. Scissors")
        print("4. Quit")

        choice = input("Enter your choice: ")

        if choice == "4":
            return None

        if choice in ["1", "2", "3"]:
            return choices[int(choice) - 1]

        print("Invalid choice! Try again.")