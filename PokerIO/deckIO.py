from dataclasses import dataclass
from Evaluation.decision import RemainingProfitableCall

@dataclass(frozen=True)
class Card:
    suit: str
    rank: str
    value: int

    def __repr__(self):
        return f"{self.rank} of {self.suit}"

#The function below creates the 52 cards deck
def CreateDeck():
    suits = ("SPADE", "CLOVER", "DIAMOND", "HEART")
    ranks = ("ACE", "2", "3", "4", "5", "6", "7", "8", "9", "10", "JACK", "QUEEN", "KING")
    deck = []

    for suit in suits:
        for rank in ranks:
            deck.append(
                Card(suit, 
                    rank,
                    RANK_VALUE[rank]
                    )
                )

    return deck

#Dictionary for inputs
SUITS = {
    "S": "SPADE",
    "C": "CLOVER",
    "D": "DIAMOND",
    "H": "HEART"
}

RANKS = {
    "A": "ACE",
    "K": "KING",
    "Q": "QUEEN",
    "J": "JACK",
    "T": "10"
}

RANK_VALUE = {
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "10": 10,
    "JACK": 11,
    "QUEEN": 12,
    "KING": 13,
    "ACE": 14
}

#Turns text like "AS", "10h" or "kd" into a Card
def ParseCard(text):
    cleaned = text.strip().upper().replace(" ", "")
    rank, suit = cleaned [:-1], cleaned[-1:]
    rank = RANKS.get(rank, rank)

    if rank not in RANK_VALUE or suit not in SUITS:
        raise ValueError(
            f"Couldn't read '{text.strip()}'. "
            "Type a rank then a suit, eg. AS, 10H or KD"
        )

    return Card(SUITS[suit], rank, RANK_VALUE[rank])

#This function allows us to input hole cards
def inputHoleCard():
    hole_cards = []

    while len(hole_cards) < 2:
        text = input(f"Enter hole card {len(hole_cards) + 1} (eg. AS, 10H, KD): ")

        try:
            card = ParseCard(text)
        except ValueError as error:
            print(error)
            continue

        if card in hole_cards:
            print("That card is already in your hand. Enter a different one.")
            continue

        hole_cards.append(card)

    return hole_cards

#This function allows us to add cards from the flop
def addFlopCards(hole_cards):
    print(f"Hole cards: {hole_cards}")

    known_cards = hole_cards.copy()

    while len(known_cards) < 5:
        text = input(
            f"Enter flop card {len(known_cards) - 1} (eg. AS, 10H, KD): "
        )

        try:
            card = ParseCard(text)
        except ValueError as error:
            print(error)
            continue

        if card in known_cards:
            print("That card is already known")
            continue

        known_cards.append(card)

    return known_cards

#This function allows us to add the turn card to the list of known cards
def addTurnCard(known_cards):
    hole_cards = known_cards[:2]
    flop_cards = known_cards[2:]

    print(f"Hole cards: {hole_cards}")
    print(f"Community cards: {flop_cards}")

    while True:
        text = input("Enter turn card (eg. AS, 10H, KD): ")

        try:
            card = ParseCard(text)
        except ValueError as error:
            print(error)
            continue

        if card in known_cards:
            print("That card is already in the list")
            continue

        known_cards.append(card)
        return known_cards

#This function allows us to add the river card to the list of known cards
def addRiverCard(known_cards):
    hole_cards = known_cards[:2]
    public_cards = known_cards[2:]

    print(f"Hole cards: {hole_cards}")
    print(f"Community cards: {public_cards}")

    while True:
        text = input("Enter river card (eg. AS, 10H, KD): ")

        try:
            card = ParseCard(text)
        except ValueError as error:
            print(error)
            continue

        if card in known_cards:
            print("That card is already in the list")
            continue

        known_cards.append(card)
        return known_cards

#This function allows us to input the number of players in the game
def inputNumPlayers():

    while True:
        try:
            players = int(input("Number of players: "))

            if players >= 2:
                return players

            print("Must be at least 2 players")

        except ValueError:
            print("Please enter a valid number")
