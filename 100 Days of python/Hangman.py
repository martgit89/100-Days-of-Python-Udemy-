import random

# A list of more varied words is usually better for a game
word_list = ["apple", "banana", "cherry", "dragon", "elephant", "hangman", "keyboard", "python", "javascript", "algorithm"]

# Hangman stages, indexed from 0 (lost) to 6 (full lives)
stages = [
# 0 lives left (LOST)
'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
========
''',
# 1 life left
'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
========
''',
# 2 lives left
'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
========
''',
# 3 lives left
'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
========
''',
# 4 lives left
'''
  +---+
  |   |
  O   |
  |   |
      |
      |
========
''',
# 5 lives left
'''
  +---+
  |   |
  O   |
      |
      |
      |
========
''',
# 6 lives left (START)
'''
  +---+
  |   |
      |
      |
      |
      |
========
'''
]

# --- Game Setup ---
lives = 6
chosen_word = random.choice(word_list)
word_length = len(chosen_word)
game_over = False

# This uses a list comprehension instead of a loop for cleaner initialization
display = ["_"] * word_length

# A set is ideal for tracking guessed letters because it automatically handles duplicates
guessed_letters = set()

print("Welcome to Hangman!")
# Optionally, remove this for a real game
# print(f"The chosen word is: {chosen_word}") 
print(stages[lives])
print(f"{' '.join(display)}\n")

# --- Game Loop ---
while not game_over:
    guess = input("Guess a letter: ").lower()
    
    # 1. Input Validation and Duplicate Guess Check
    if len(guess) != 1 or not guess.isalpha():
        print("🛑 Invalid input. Please guess a single letter.")
        continue
    
    if guess in guessed_letters:
        print(f"✅ You already guessed the letter '{guess}'.")
        print(f"Current word: {' '.join(display)}")
        print(stages[lives])
        continue
    
    guessed_letters.add(guess)

    # 2. Check Guess and Update Display
    if guess in chosen_word:
        print("👍 Correct guess!")
        # Iterate through the word to reveal the letter(s)
        for position, letter in enumerate(chosen_word):
            if letter == guess:
                display[position] = letter
    else:
        # 3. Handle Incorrect Guess
        lives -= 1
        print(f"👎 Incorrect guess! You lose a life.")
        print(f"The letter '{guess}' is not in the word.")
        
        # Check for Game Loss
        if lives == 0:
            game_over = True
            print(stages[lives])
            print(f"\n💔 You lose! The word was **{chosen_word.upper()}**.")
            break # Exit the loop immediately
    
    # 4. Print Current State
    print(stages[lives])
    print(f"{' '.join(display)}")

    # 5. Check for Win Condition
    if "_" not in display:
        game_over = True
        print(f"\n🎉 You win! You guessed the word **{chosen_word.upper()}**.")