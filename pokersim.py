import os

from pokerIO import (
    CreateDeck,
    inputHoleCard,
    addFlopCards,
    addTurnCard,
    addRiverCard,
    inputNumPlayers
)
from pokerMC_multi import MonteCarloEquityMulti
from performance import InputTargetSeconds, EstimateInitialSimulationCount ,EstimateSimulationCount
from decision import CallEV, PotOdds

def main():
    worker_count = os.cpu_count() or 1

    print(f"Workers available: {worker_count}")

    deck = CreateDeck()

    num_players = inputNumPlayers()

    print(f"Players at table: {num_players}")

    target_seconds = InputTargetSeconds()

    simulation_count = EstimateInitialSimulationCount(
        num_players,
        target_seconds=target_seconds,
        workers=worker_count,
        safety_factor=0.90
    )

    print(
        f"Calibrated simulation count: "
        f"{simulation_count:,}"
    )

    known_cards = inputHoleCard()

    for card in known_cards:
        deck.remove(card)

    equity = MonteCarloEquityMulti(
        known_cards,
        deck,
        num_players,
        simulation_count,
        worker_count
    )
    expected_value = CallEV(equity, pot, call_amount)
    pot = PotOdds(pot, call_amount)

    print(f"Preflop equity: {equity:.2%}")


if __name__ == "__main__":
    main()