# performance.py

import time
import os

from PokerIO.deckIO import CreateDeck, ParseCard
from Evaluation.pokerMC_multi import MonteCarloEquityMulti



MIN_CALIBRATION_TIME = 2.0
MAX_CALIBRATION_TIME = 5.0

def CountWorkers():

    workers = os.cpu_count() or 1

    print(f"Workers available: {workers}")

    return workers

def CalibrateThroughput(
        known_cards,
        remaining_deck,
        num_players,
        workers=None,
        initial_simulations=500_000):

    if workers is None:
        workers = os.cpu_count()

    simulations = initial_simulations

    while True:

        start = time.perf_counter()

        MonteCarloEquityMulti(
            known_cards,
            remaining_deck,
            num_players,
            simulations,
            workers
        )

        elapsed = (
            time.perf_counter() - start
        )

        # Good measurement window
        if elapsed >= MIN_CALIBRATION_TIME:

            throughput = (
                simulations /
                elapsed
            )

            return {
                "throughput": throughput,
                "simulations": simulations,
                "elapsed": elapsed
            }

        # Prevent runaway calibration
        if elapsed >= MAX_CALIBRATION_TIME:

            throughput = (
                simulations /
                elapsed
            )

            return {
                "throughput": throughput,
                "simulations": simulations,
                "elapsed": elapsed
            }

        simulations *= 2

def EstimateSimulationCount(
        known_cards,
        remaining_deck,
        num_players,
        target_seconds,
        workers=None,
        safety_factor=0.90):

    calibration = CalibrateThroughput(
        known_cards,
        remaining_deck,
        num_players,
        workers
    )

    throughput = calibration[
        "throughput"
    ]

    return int(
        throughput *
        target_seconds *
        safety_factor
    )

def EstimateInitialSimulationCount(
        num_players,
        target_seconds=1.0,
        workers=None,
        safety_factor=0.90):

    known_cards = [
        ParseCard("As"),
        ParseCard("Kh")
    ]

    deck = CreateDeck()

    remaining_deck = [
        card
        for card in deck
        if card not in known_cards
    ]

    return EstimateSimulationCount(
        known_cards,
        remaining_deck,
        num_players,
        target_seconds,
        workers,
        safety_factor
    )

def InputTargetSeconds():

    while True:
        try:
            target_seconds = float(
                input(
                    "Target simulation time (seconds): "
                )
            )

            if target_seconds > 0:
                return target_seconds

            print(
                "Please enter a value greater than 0."
            )

        except ValueError:
            print(
                "Please enter a valid number."
            )