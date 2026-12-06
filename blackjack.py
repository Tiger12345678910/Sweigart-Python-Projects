# Tiger Mao
# December 2, 2026
# Project 4 -- Blackjack

import random
import sys

# Prints opening message
print("Blackjack, by Tiger Mao")

# Generates the entire deck with corresponding values
suits = [chr(9824), chr(9829), chr(9830), chr(9827)]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

cards = [(suit, rank) for suit in suits for rank in ranks]
values = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, (1, 11)] * 4

deck = dict(zip(cards, values))

# Empty card ASCII art
empty_card = """
_____
|## |
|###|
| ##|
‾‾‾‾‾
"""

# Money balance, starts at 5,000
money = 5000

def rules():
	"""Prints the rules for the game. Runs on user request."""
	print("""
	Rules:
 		Try to get as close to 21 without going over.
 		Kings, Queens, and Jacks are worth 10 points.
 		Aces are worth 1 or 11 points.
 		Cards 2 through 10 are worth their face value.
 		(H)it to take another card.
		(S)tand to stop taking cards.
		On your first play, you can (D)ouble down to increase your bet
		but must hit exactly one more time before standing.
		In case of a tie, the bet is returned to the player.
		The dealer stops hitting at 17.
	""")

def user_bet():
	global money
	"""Asks the user for a bet and then returns its value."""
	bet = 0
	while ((bet < 1) or (bet > money) or (isinstance(bet, int) != True)) and (bet != "QUIT"):
		try:
			bet = int(input("How much do you bet? (1-5000, or QUIT): "))
		except ValueError:
			sys.exit()

	money -= bet
	return bet

def generate_card():
	global cards
	"""Generates a random card from the deck of 52 cards, then removes it from deck."""
	random_i = random.randrange(0, len(deck))
	cards = list(deck.keys())
	card = cards.pop(random_i)
	value = deck.pop(card)
	return (card, value)

def make_card_art(grouping):
	"""Gets a random card + value, generates the art for that card."""
	card = grouping[0]
	if grouping[0][1] != "10":
		art = f"""
_____
|{card[1]}  |
| {card[0]} |
|  {card[1]}|
‾‾‾‾‾
		"""
	else:
		art = f""" 
_____
|10 |
| {card[0]} |
| 10|
‾‾‾‾‾"""
	return art

def join_cards(card1, card2):
	"""Joins two ASCII art cards together."""
	lines = [f"{a} {b}" for a, b in zip(card1.splitlines(), card2.splitlines())]
	combined = "\n".join(lines)
	return combined

def card_init():
	"""Initalizes the dealer and player cards, stores and prints them."""
	card1 = 