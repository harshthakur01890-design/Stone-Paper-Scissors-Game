from utils import choices
import random

def computer_choice():
    computer_choice = random.choice(choices)
    print(f"Computer choice is : {computer_choice}")
    return computer_choice