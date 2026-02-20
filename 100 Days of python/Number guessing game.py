from random import randint
import sys 

EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5

def check_answer(user_guess, actual_answer, turns_remaining):
    """Checks the guess against the answer and returns the number of turns remaining."""
    if user_guess > actual_answer:
        print("Too high.")
        return turns_remaining - 1
    elif user_guess < actual_answer:
        print("Too low.")
        return turns_remaining - 1
    else:
        print(f"You got it! The correct answer is {actual_answer}")
        return 0 

def set_difficulty():
    """Sets the number of turns based on user input."""
    level = input("Choose a difficulty. Type 'easy' or 'hard': ")
    if level =="easy":
        return EASY_LEVEL_TURNS
    else:
        return HARD_LEVEL_TURNS

def game():
    """Contains the main logic for a single round of the game."""
    print("Welcome to the number guessing game!")
    print("I am thinking of a number between 1 and 100.")
    answer = randint(1, 100)
    

    turns = set_difficulty()
    guess = 0
    
    while guess != answer and turns > 0:
        print(f"\nYou have {turns} attempts remaining to guess the number.")
        try:
            guess = int(input("Make a guess: "))
            turns = check_answer(guess, answer, turns)

            if turns == 0 and guess != answer:
                print("You have run out of guesses, you lose.")
                print(f"The answer was {answer}")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

while True:
    game() 
    
    play_again = input("\nDo you want to play another game? Type 'y' or 'n': ").lower()
    if play_again != "y":
        print("Thanks for playing! Goodbye.")
        sys.exit() 
    else:
        
        print("\n" * 3)


