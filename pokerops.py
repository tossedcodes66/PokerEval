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
    inputPotSize
)
from pokerMC_multi import MonteCarloEquityMulti
from performance import InputTargetSeconds, EstimateInitialSimulationCount ,EstimateSimulationCount
from decision import CallEV, PotOdds

def SetupSimulation():
    print("\n=== Poker Simulation Setup ===")

    workers = os.cpu_count() or 1
    num_players = inputNumPlayers()
    target_seconds = InputTargetSeconds()

    return {
        "workers": workers,
        "num_players": num_players,
        "target_seconds": target_seconds
    }