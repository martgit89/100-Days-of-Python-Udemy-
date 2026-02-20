import random

def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card

def calculate_score(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)
    
    return sum(cards)

def compare(u_score, c_score):
    if u_score == c_score:
        return "Draw"
    elif c_score == 0:
        return "Lose, Opponent has a Blackjack!"
    elif u_score == 0:
        return "Win with a Blackjack!"
    elif u_score > 21:
        return "You went over, You lose!"
    elif c_score > 21:
        return "Opponent went over, You win!"
    elif u_score > c_score:
        return "You win!"
    else:
        return "You lose"
 
def play_game():       
    user_cards = []
    computer_cards = []
    # Initialize scores to something other than the 'blackjack' value (0)
    computer_score = 0
    user_score = 0
    is_game_over = False

    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())
        
    while not is_game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"Your cards: {user_cards}, current score: {user_score}")
        print(f"Computers first card: {computer_cards[0]}")
            
        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            user_should_deal = input("type 'y' to get another card, type 'n' to pass: ")
            if user_should_deal == "y":
                user_cards.append(deal_card())
            else:
                is_game_over = True

    # The while loop for the computer should run AFTER the user finishes their turn, 
    # but still inside the main game function.
    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)
        
    print(f"Your final hand: {user_cards}, final score: {user_score}")
    print(f"Computers final hand: {computer_cards}, final score: {computer_score}")    
    print(compare(user_score, computer_score))

    # This handles replaying the game in a better loop structure:
    if input("Do you want to play another game of Blackjack? Type 'y' or 'n': ") == "y":
        print("\n" * 5)
        play_game()

# --- The required line to start the program ---
play_game()
