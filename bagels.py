# Tiger Mao
# November 30, 2026
# Project 1 -- Bagels

import random
import sys

# These are constants that stay relatively unchanged
NUM_LENGTH = 3
MAX_GUESSES = (NUM_LENGTH * 3) + 1

def generate_num():
    global num
    """Creates a randomly generated number string."""
    num = ""
    for i in range(NUM_LENGTH):
        num += str(random.randint(0, 9))
        
def generate_string():
    global num
    """Creates a randomly generated number + letter string."""
    
    # Database of available characters
    allowed_chars = "abcdefghijklmnopqrstuvwxyz0123456789"
    num = ""
    for i in range(NUM_LENGTH):
        num += allowed_chars[random.randrange(0, len(allowed_chars))]

def start():
    """Gives the user instructions at the beginning."""
    print("Bagels, a deductive logic game.")
    print("By Tiger Mao\n")
    
    print(f"""
        There are two gamemodes:
          Easy - only numbers
          Hard - numbers + letters, but guess count doubles
          
        I am thinking of a {NUM_LENGTH}-digit number/string. Try to guess what it is.
        Here are some clues:
        When I say:     That means:
          Pico            One character is correct but in the wrong position.
          Fermi           One character is correct and in the right position.
          Bagels          No character is correct.
          
        I have thought up a sequence.
        You have {MAX_GUESSES} guesses on Easy mode, {MAX_GUESSES * 2} guesses on Hard mode.
        """)

def check_guess(guess):
    """Checks if a value is equal to the random sequence."""
    return guess == num

def user_guess():
    global guess
    """Makes the user guess for a number, then gives a statement."""
    
    # Gets a guess from the user, creates a separated copy of the real number and the guess
    guess = input("Give me a three digit sequence: ")
        
    # Checks for equality
    if check_guess(guess) == True:
        print("You got it!\n")
        play_again()
    else:
        # Adds Pico/Fermi to a string
        # Bagel only happens when both of them are 0
        msg = ""
        
        for i in range(len(guess)):
            char = guess[i]
            if char in num:
                if char == num[i]:
                    msg += "Fermi "
                else:
                    msg += "Pico "
        
        # Prints the final verdict
        if msg == "":
            print("Bagels")
        else:
            print(msg)
        print()

def play_again():
    quit_or_no = input("Do you want to play again (yes or no)? ")
    if quit_or_no == "yes":
        print("\n\n")
        game_loop()
    else:
        input("\n\nThanks for playing! Press Enter to exit.")
        sys.exit()
       
def game_loop():
    global MAX_GUESSES
    """Main game after Start."""
    # Asks what mode the user wants to play
    nums_or_no = input("Select a mode (easy/hard): ")
    if nums_or_no == "easy":
        generate_num()
    else:
        MAX_GUESSES *= 2
        generate_string()
    counter = 1
    guess = ""
    while counter <= MAX_GUESSES and check_guess(guess) == False:
        print(f"Guess #{counter}:")
        user_guess()
        counter += 1
    if counter == (MAX_GUESSES + 1):
        print(f"You ran out of guesses! The answer was {num}!\n")
    play_again()
 
def main():
    start()
    game_loop()
    
if __name__ == "__main__":
    main()