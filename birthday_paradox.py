# Tiger Mao
# December 1, 2026
# Project 2 -- Birthday Paradox

import random
from collections import Counter
from datetime import date, timedelta

# Constant - represents how many times the simulation will run
ITERATIONS = 100_000

# Prints the introductory message
print("Birthday Paradox, by Tiger Mao")
print("Sharing a birthday with someone in the room is surprisingly high!\n")

# Count to represent the amount of generations - temporarily 101
count = 101

def birthday_count():
    global count
    """Asks the user for a number of random birthdays."""
    while count > 100 or count < 1:
        count = int(input("How many birthdays shall I generate (Max 100)? "))
    return count

def generate_dates(count):
    """Generates the requested number of dates in abbreviated format."""
    # Important variables
    dates = []
    today = date.today()
    
    # Loops the requested number, generates random date
    for _ in range(count):
        days_difference = random.randrange(0, 365)
        random_date = (today + timedelta(days=days_difference)).strftime("%b %d")
        dates.append(random_date)
    
    return dates

def print_birthdays(dates):
    """Gets a list, prints the dates separated by commas."""
    print(f"\nHere are {len(dates)} birthdays: ")
    for item in dates[:-1]:
        print(item, end=", ")
    print(dates[-1])
    print()

def print_duplicates(dates):
    """Gets a list, checks and prints any duplicates."""
    
    # Creates a dictionary for dates and their counts
    counts = Counter(dates)
    duplicates = []
    
    # Finds the duplicate values by looking at the valu
    for pair in counts.items():
        if pair[1] > 1:
            duplicates.append(pair[0])
    
    # Message stem
    msg = "In this simulation, multiple people have a birthday on: "
    
    # Adds the duplicates to the end of the message stem
    for i in range(len(duplicates) - 1):
        msg += (duplicates[i] + ", ")
    if duplicates:
        msg += duplicates[-1]
        print(msg)
        print()
    else:
        print("There are no duplicate birthdays.\n")

def long_simulation():
    """Generates birthdays many times based on the iterations constant."""
    print(f"Generating {count} birthdays {ITERATIONS} times...")
    input("Press Enter to begin...")
    print(f"Let's run another {ITERATIONS} simulations.\n")
    
    # Keeps track of how many times duplicates appear
    duplicate_count = 0
    for i in range(1, (ITERATIONS + 1)):
        if (i % 1000) == 0:
            print(f"{i} simulations run...")
        dates = generate_dates(count)
        if len(dates) != len(set(dates)):
            duplicate_count += 1
    print()
    
    # Prints results + probability
    print(f"Out of {ITERATIONS} simulations of {count} people, there was a")
    print(f"matching birthday in that group {duplicate_count} times. This means")
    print(f"that {count} people have a {duplicate_count / 1000} % chance of")
    print("having a matching birthday in their group.")
    print("That's probably more than you would think!")
    
def main():
    """Main program for the simulation."""
    count = birthday_count()
    dates = generate_dates(count)
    print_birthdays(dates)
    print_duplicates(dates)
    long_simulation()
    
if __name__ == "__main__":
    main()