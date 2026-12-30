from deckIO import(
    CreateDeck,
    inputHoleCard,
    addFlopCards,
    addTurnCard,
    addRiverCard,
    inputNumPlayers
)

from performance import(
    CountWorkers,
    EstimateInitialSimulationCount,
    EstimateSimulationCount,
    InputTargetSeconds
)

from StackIO import(
    inputBank,
    inputStack,
    inputCallAmount,
    inputPotSize
)

from actionIO import(
    PlayerAction, 
    OpponentRaised, 
    allOpponentsFolded
)

from decision import(
    CallEV,
    PotOdds
)

from pokerMC_multi import MonteCarloEquityMulti

def printWelcome():
    print(
        "\n====================\n"
        "WELCOME TO POKEREVAL\n"
        "====================\n"
        "\nLET'S GO GAMBLING!!!\n"
    )

def Computation(
        known_cards,
        deck,
        sim_count,
        workers,
        calling_cost
):
    num_players = inputNumPlayers()
    
    equity = MonteCarloEquityMulti(
        known_cards, 
        deck,
        num_players, 
        sim_count, 
        workers
        )

    current_pot = inputPotSize()
    expected_value = CallEV(
        equity, 
        current_pot, 
        calling_cost
        )
    pot_odds = PotOdds(
        current_pot,
        calling_cost
    )

    #Print computations
    print(f"\nCurrent pot: {current_pot}\n")
    print(f"Equity: {equity:.2%}")
    print(f"Pot odds: {pot_odds}")
    print(f"Expected value: {expected_value}")

    return num_players, current_pot, equity

def inputWinnings(stack):
    while True:
        try:
            winnings = int(input("Chips won this hand (0 if you lost): "))

            if winnings >= 0:
                return stack + winnings

            print("Must be 0 or more")

        except ValueError:
            print("Please enter a valid number")  

STREET = {
    0: "PREFLOP",
    1: "FLOP",
    2: "TURN",
    3: "RIVER"
}

def GameLogic(stack, target_seconds, sim_count, workers):

    count = 0

    deck = CreateDeck()
    bet_ammount = 0

    while count <= 3:

        opponent_raised = True
        street = STREET[count]

        #Preflop street
        if street == "PREFLOP":

            known_cards = inputHoleCard()

            for card in known_cards:
                deck.remove(card)

            calling_cost = 0

            while opponent_raised == True:

                calling_cost = inputCallAmount(stack)

                num_players, current_pot, equity = Computation(
                    known_cards,
                    deck,
                    sim_count,
                    workers,
                    calling_cost
                )

                stack, bet_ammount, action = PlayerAction(
                    stack,
                    bet_ammount,
                    calling_cost,
                    equity,
                    current_pot
                )

                print(
                    f"\nStack: {stack}\n"
                    f"Bet ammount: {bet_ammount}"
                    )

                if action == "FOLD":
                    return stack
                
                opponent_raised = OpponentRaised()

                if opponent_raised == False:
                    if allOpponentsFolded():
                        return inputWinnings(stack)
                    
                    count += 1

        #Flop street
        if street == "FLOP":

            sim_count = EstimateSimulationCount(
                known_cards,
                deck,
                num_players,
                target_seconds,
                workers,
                safety_factor=0.90
            )
            print(f"Number of simulations: {sim_count}\n")

            known_cards = addFlopCards(known_cards)

            for card in known_cards[2:5]:
                deck.remove(card)

            while opponent_raised == True:
                calling_cost = inputCallAmount(stack)

                num_players, current_pot, equity = Computation(
                    known_cards,
                    deck,
                    sim_count,
                    workers,
                    calling_cost
                )

                stack, bet_ammount, action = PlayerAction(
                    stack,
                    bet_ammount,
                    calling_cost,
                    equity,
                    current_pot
                )

                if action == "FOLD":
                    return stack
                
                opponent_raised = OpponentRaised()

                if opponent_raised == False:
                    if allOpponentsFolded():
                        return inputWinnings(stack)
                    
                    count += 1

        if street == "TURN":

            sim_count = EstimateSimulationCount(
                known_cards,
                deck,
                num_players,
                target_seconds,
                workers,
                safety_factor=0.90
            )
            print(f"Number of simulations: {sim_count}\n")

            known_cards = addTurnCard(known_cards)
            deck.remove(known_cards[5])

            while opponent_raised == True:
                calling_cost = inputCallAmount(stack)

                num_players, current_pot, equity = Computation(
                    known_cards,
                    deck,
                    sim_count,
                    workers,
                    calling_cost
                )

                stack, bet_ammount, action = PlayerAction(
                    stack,
                    bet_ammount,
                    calling_cost,
                    equity,
                    current_pot
                )

                if action == "FOLD":
                    return stack
                
                opponent_raised = OpponentRaised()

                if opponent_raised == False:
                    if allOpponentsFolded():
                        return inputWinnings(stack)
                    
                    count += 1
                    break

        if street == "RIVER":

            sim_count = EstimateSimulationCount(
                known_cards,
                deck,
                num_players,
                target_seconds,
                workers,
                safety_factor=0.90
            )
            print(f"Number of simulations: {sim_count}\n")

            known_cards = addRiverCard(known_cards)
            deck.remove(known_cards[6])

            while opponent_raised == True:
                calling_cost = inputCallAmount(stack)

                num_players, current_pot, equity = Computation(
                    known_cards,
                    deck,
                    sim_count,
                    workers,
                    calling_cost
                )

                stack, bet_ammount, action = PlayerAction(
                    stack,
                    bet_ammount,
                    calling_cost,
                    equity,
                    current_pot
                )

                if action == "FOLD":
                    return stack    
                
                opponent_raised = OpponentRaised()

                if opponent_raised == False:
                    if allOpponentsFolded():
                        return inputWinnings(stack)
                    
                    count += 1

    return inputWinnings(stack)

def ExitTable(bank, stack):
    while True:
        answer = input("Do you want to exit the table? (y/n): ").strip().lower()

        if answer in ("y", "yes"):
            bank += stack
            stack = 0

            return bank, stack
        elif answer in ("n", "no"):

            return bank, stack

def ReturntoTable():
    while True:
        answer = input("Do you want to continue gambling? (y/n): ").strip().lower()

        if answer in ("y", "yes"):
            return True
        elif answer in ("n", "no"):
            return False

def main():

    workers = CountWorkers()

    printWelcome()

    target_seconds = InputTargetSeconds()
    num_players = inputNumPlayers()

    sim_count = EstimateInitialSimulationCount(
        num_players,
        target_seconds,
        workers,
        safety_factor=0.95
    )
    print(f"Number of simulations: {sim_count}\n")

    bank = inputBank()
    at_table = True

    while bank != 0 and at_table == True:
        stack = inputStack(bank)
        bank -= stack

        while stack != 0:
            stack = GameLogic(
                stack,
                target_seconds,
                sim_count,
                workers
            )

            print(
                f"Bank: {bank}\n"
                f"Stack: {stack}\n"
            )
            bank, stack = ExitTable(bank, stack)

        at_table = ReturntoTable()

if __name__ == "__main__":
    main()