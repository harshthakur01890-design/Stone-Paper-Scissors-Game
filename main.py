from play_game import play_game

def main_game():
    while True:
        print("\n---- Welcome to the Stone Paper Scissor Game ----")
        print("1. Play Game")
        print("2. Exit")
        choice = int(input("Enter your choice (1 or 2): "))
        if choice == 1:
            play_game()
        elif choice == 2:
            print("Thank you for playing")
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")

main_game()