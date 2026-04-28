from user import user_choice
from computer import computer_choice

def play_game():
    user_choice_value = user_choice()
    if user_choice_value is None:
        return
    computer_choice_value = computer_choice()
    if user_choice_value == computer_choice_value:
        print("It's tie")
    elif (user_choice_value == "stone" and computer_choice_value == "scissor"):
        print("You win")
    elif (user_choice_value == "paper" and computer_choice_value == "stone"):
        print("You win")
    elif (user_choice_value == "scissor" and computer_choice_value == "paper"):
        print("You win")
    elif (user_choice_value == "stone" and computer_choice_value == "paper"):
        print("Computer wins")
    elif (user_choice_value == "scissor" and computer_choice_value == "stone"):
        print("Computer wins")
    elif (user_choice_value == "paper" and computer_choice_value == "scissor"):
        print("Computer wins")