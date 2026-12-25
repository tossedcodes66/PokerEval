from Evaluation.pokerMC import MonteCarloBatch

from concurrent.futures import ProcessPoolExecutor


def MonteCarloEquityMulti(
        known_cards,
        remaining_deck,
        num_player,
        num_simulations,
        workers=4):

    batch_size = (
        num_simulations // workers
    )

    remainder = (
        num_simulations % workers
    )

    tasks = []

    for i in range(workers):

        simulations = batch_size

        if i < remainder:
            simulations += 1

        tasks.append(
            (
                known_cards,
                remaining_deck,
                num_player,
                simulations
            )
        )

    total_equity = 0.0

    with ProcessPoolExecutor(
            max_workers=workers) as executor:

        futures = [
            executor.submit(
                MonteCarloBatch,
                *task
            )
            for task in tasks
        ]

        for future in futures:
            total_equity += (
                future.result()
            )

    return (
        total_equity /
        num_simulations
    )