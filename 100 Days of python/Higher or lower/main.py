from game_data import data
import random


# Formats the account data into a printable format. 
def format_data(account):
    account_name = account["name"]
    account_descrip = account["description"]
    account_country = account["country"]
    return f"{account_name}, a {account_descrip}, from {account_country}"

# Takes a user's guess and the followers counts and returns if they have got it right.
def check_answer(user_guess, a_followers, b_followers):
    # Convert guess to lowercase for comparison
    user_guess = user_guess.lower() 
    if a_followers > b_followers:
        return user_guess == "a"
    else:
        return user_guess == "b"

# --- Main Game Loop Starts Here ---
play_again = True
while play_again:
    score = 0
    game_should_continue = True
    account_b = random.choice(data)
    
    # Inner loop for the current single game session
    while game_should_continue:
        account_a = account_b
        account_b = random.choice(data)
        
        while account_a == account_b:
            account_b = random.choice(data)
            
        # clear() # Use this if you import clear
        print(f"Compare A: {format_data(account_a)}.")
        print(f"Against B: {format_data(account_b)}.")
            
        guess = input("Who has more followers? Type 'A' or 'B': ")
        
        print("\n" * 5)
        
        a_follower_count = account_a["follower_count"]
        b_follower_count = account_b["follower_count"]
        
        is_correct = check_answer(guess, a_follower_count, b_follower_count)

        if is_correct:
            score += 1
            print(f"You are correct! Current score: {score}")
        else:
            game_should_continue = False
            print(f"Sorry that is incorrect! Final score is: {score}")

    # --- End of single game session ---

    # Ask the user if they want to play again
    user_choice = input("Game over. Enter 'Y' to play again, or 'B' to finish: ")
    if user_choice.lower() != 'y':
        play_again = False
        print("Thanks for playing! Goodbye.")
