import random

# Constants
ROCK = 'R'
PAPER = 'P'
SCISSORS = 'S'

# Mapping for computer choice
choices = [ROCK, PAPER, SCISSORS]
choice_names = {'R': 'Rock', 'P': 'Paper', 'S': 'Scissors'}

# Game loop
while True:
    user_choice = input("What do you choose? Type R for Rock, P for Paper, and S for Scissors: ").upper()

    if user_choice not in choices:
        print("Invalid input. You lose this round!")
    else:
        computer_choice = random.choice(choices)
        print(f"You chose {choice_names[user_choice]}")
        print(f"Computer chose {choice_names[computer_choice]}")

        # Game logic
        if user_choice == computer_choice:
            print("It's a draw!")
        elif (user_choice == ROCK and computer_choice == SCISSORS) or \
             (user_choice == PAPER and computer_choice == ROCK) or \
             (user_choice == SCISSORS and computer_choice == PAPER):
            print("You win!")
        else:
            print("You lose!")

    # Ask if the user wants to play again
    play_again = input("Do you want to play again? (Y/N): ").strip().upper()
    if play_again != 'Y':
        print("Thanks for playing!")
        break
