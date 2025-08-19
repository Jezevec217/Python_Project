"""
main.py: druhý projekt do Engeto Online Python Akademie

author: Petr Pajdla
email: pajdlapetr2@seznam.cz
"""

import random
import time

# Run the gamePrints the initial welcome message to greet the player and explain the game.

def print_welcome_message():
    print("Hi there!")
    print("-" * 47)
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print("-" * 47)

def generate_secret_number():
    
    # Random 4-digit number with unique digits and no leading zero.
    
    digits = list(range(10))
    random.shuffle(digits)
    while digits[0] == 0:
        random.shuffle(digits)
    secret = digits[:4]
    return int(''.join(map(str, secret)))

def is_valid_guess(guess_str):
    
    # User's input to ensure it meets game requirements.
    
    if not guess_str.isdigit():
        print("Error: Please enter only numeric digits.")
        return False
    if len(guess_str) != 4:
        print("Error: Please enter exactly 4 digits.")
        return False
    if guess_str[0] == '0':
        print("Error: The number cannot start with zero.")
        return False
    if len(set(guess_str)) != len(guess_str):
        print("Error: Digits must be unique.")
        return False
    return True

def evaluate_guess(secret, guess):
    
    # Player's guess against the secret number.
    
    bulls = sum(1 for i in range(4) if secret[i] == guess[i])
    cows = sum(1 for digit in guess if digit in secret) - bulls
    return bulls, cows

def format_feedback(bulls, cows):
    
    # Feedback message for bulls and cows, handling singular/plural forms.

    bull_str = "bull" if bulls == 1 else "bulls"
    cow_str = "cow" if cows == 1 else "cows"
    return f"{bulls} {bull_str}, {cows} {cow_str}"

def main():
    
    # Main game loop that orchestrates the game flow, including input handling,
    # guess evaluation, time tracking, and game statistics.
    
    print_welcome_message()
    secret_number = generate_secret_number()
    secret_str = str(secret_number).zfill(4)
    guesses = 0
    start_time = time.time()
    game_stats = []

    while True:
        print("Enter a number:")
        print("-" * 47)
        guess_str = input(">>> ").strip()
        
        if not is_valid_guess(guess_str):
            continue
        
        guesses += 1
        bulls, cows = evaluate_guess(secret_str, guess_str)
        
        if bulls == 4:
            end_time = time.time()
            elapsed_time = end_time - start_time
            minutes = int(elapsed_time // 60)
            seconds = int(elapsed_time % 60)
            print(f"Correct, you've guessed the right number in {guesses} guesses!")
            print(f"Time taken: {minutes} minutes and {seconds} seconds")
            print("-" * 47)
            print("That's amazing!")
            game_stats.append(guesses)
            break
        
        print(format_feedback(bulls, cows))
        print("-" * 47)
    
    # Display game statistics if any games were played.

    if game_stats:
        avg_guesses = sum(game_stats) / len(game_stats)
        print(f"\nGame Statistics:")
        print(f"Average guesses per game: {avg_guesses:.2f}")
        print(f"Total games played: {len(game_stats)}")

# Run the game
if __name__ == "__main__":
    main()