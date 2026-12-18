from dataclasses import dataclass
from decision import RemainingProfitableCall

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

#This function allows us to input the bank amount
def inputBank():

    while True:
        try:
            bank = int(input("Enter bank amount: "))

            if bank > 0:
                return bank

            print("Must be a positive amount")

        except ValueError:
            print("Please enter a valid bank amount")

#This function allows us to input the stack
def inputStack(bank):

    while True:
        try:
            stack = int(input("Enter stack amount: "))

            if stack > 0 and stack <= bank:
                return stack

            print("Must be a postive amount")

        except ValueError:
            print("Please enter a valid stack amount")

#This function allows us to input the call amount for each bet
def inputCallAmount(stack):

    while True:
        try:
            call_amount = int(input("Enter call amount: "))

            if 0 <= call_amount <= stack:
                return call_amount

            print("Must be a positive amount")

        except ValueError:
            print("Please enter a valid call")

#This function allows us to input the pot ammount for each bet
def inputPotSize():

    while True:
        try:
            current_pot = int(input("Enter current pot size: "))

            if current_pot > 0:
                return current_pot

            print("Must be a positive amount")

        except ValueError:
            print("Please enter a valid pot size")

#Input player actions and output changes to bank, stack and risk amount
def inputPlayerAction(
        table, 
        call_amount,  
        equity,
        current_pot):

    stack = table[0]
    risk_amount = table[1]
    
    try:
        print(
            "\nEnter your action:\n"
            "(1) Call/Check\n"
            "(2) Raise\n"
            "(3) Fold"
        )

        choice = int(input("Enter choice 1-3: "))

        #Player chooses to call/check

        if choice == 1:
            if call_amount == 0:
                print("===Check===")

                return [stack, risk_amount]

            return stack - call_amount, risk_amount

        #Player chooses to raise

        if choice == 2:
            max_call = RemainingProfitableCall(equity, current_pot, risk_amount)

            print(f"Maximum profitable bet: {max_call}")

            try:
                bet = int(input("Enter bet amount: "))

                if bet <= stack:
                    return stack - bet

                print("Must be less than or equal to stack")

            except ValueError:
                print("Enter a valid bet size")

        #Player chooses to fold

        if choice == 3:
            print("FOLD T_T")

            return stack - risk_amount

    except ValueError:
        print("Please enter a valid choice")

#Output bank and stack for confirmation

def outputBankStack(bank, stack):

    print(f"Bank: {bank}")
    print(f"Stack: {stack}")

#Output stack and risk amount

def outputStackRisk(table):

    print(f"Stack: {table[0]}")
    print(f"Risk amount: {table[1]}")