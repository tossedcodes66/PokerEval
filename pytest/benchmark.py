import time
import os

from PokerIO.deckIO import CreateDeck, ParseCard
from Evaluation.pokerMC_multi import MonteCarloEquityMulti


def benchmark(
        simulations,
        players=2,
        workers=None):

    if workers is None:
        workers = os.cpu_count() or 1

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

    start = time.perf_counter()

    equity = MonteCarloEquityMulti(
        known_cards,
        remaining_deck,
        players,
        simulations,
        workers
    )

    elapsed = time.perf_counter() - start

    print(
        f"{simulations:,} simulations | "
        f"{elapsed:.3f}s | "
        f"{simulations / elapsed:,.0f} sims/sec | "
        f"equity={equity:.4f}"
    )


def benchmark_simulation_scaling():

    print("\n=== Simulation Scaling ===\n")

    test_sizes = [
        100_000,
        250_000,
        500_000,
        1_000_000,
        2_000_000,
        4_000_000
    ]

    for simulations in test_sizes:
        benchmark(simulations)


def benchmark_worker_scaling():

    print("\n=== Worker Scaling ===\n")

    workers_available = os.cpu_count() or 1

    worker_counts = [
        count
        for count in [1, 2, 4, 8, 16]
        if count <= workers_available
    ]

    for workers in worker_counts:
        print(f"\nWorkers: {workers}")

        benchmark(
            simulations=1_000_000,
            workers=workers
        )


def main():

    print(
        f"CPU cores available: "
        f"{os.cpu_count() or 1}"
    )

    benchmark_simulation_scaling()

    benchmark_worker_scaling()


if __name__ == "__main__":
    main()