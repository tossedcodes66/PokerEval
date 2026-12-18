import os

from pokerIO import (
    CreateDeck,
    inputHoleCard,
    addFlopCards,
    addTurnCard,
    addRiverCard,
    inputNumPlayers,
    inputStack,
    inputBank,
    inputCallAmount,
    inputPotSize,
    inputPlayerAction,
    outputBankStack
)
from pokerMC_multi import MonteCarloEquityMulti
from performance import InputTargetSeconds, EstimateInitialSimulationCount ,EstimateSimulationCount
from decision import CallEV, PotOdds

def main():
    #Sets up the system
    
    workers = os.cpu_count() or 1

    print(f"Workers available: {workers}")

    #Input player information

    bank = inputBank()
    stack = inputStack(bank)
    bank =- stack

    outputBankStack()

    while stack != 0:

        #Sets up the table
    
        num_players = inputNumPlayers()
        time_limit = InputTargetSeconds()
    
        num_simulation = EstimateInitialSimulationCount(num_players, time_limit, workers=workers, safety_factor=0.90)
    

        risk_amount = 0

        deck = CreateDeck()

        known_cards = inputHoleCard()

        for card in known_cards:
            deck.remove(card)

        #Turn input

        current_pot = inputPotSize()
        call_amount = inputCallAmount()

        #Bet computations
    
        risk_amount += call_amount

        equity = MonteCarloEquityMulti(known_cards, deck, num_simulation, workers)
        expected_value = CallEV(equity, current_pot)
        pot_odds = PotOdds(current_pot, risk_amount)

        print(f"Risk amount: {risk_amount}")
        print(f"Equity: {equity:.2%}")
        print(f"Expected call value: {expected_value:.2f}")
        print(f"Pot Odds: {pot_odds:.2f}")

        #Turn Action

        stack = inputPlayerAction(
            stack,
            call_amount,
            current_pot,
            current_pot,
            risk_amount
        )

if __name__ == "__main__":
    main()