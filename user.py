from utils import choices

def user_choice():
    user_choice = input("Enter Your Choice : ").lower()
    if user_choice in choices:
        print(f"Your choice is : {user_choice}")
        return user_choice
    else:
        print("Not a valid choice")
        return None