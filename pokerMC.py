import random
from Evaluation.score import EvalStrength

def MonteCarloBatch(
        known_cards,
        remaining_deck,
        num_player,
        num_simultation):

    hole_cards = known_cards[:2]
    board = known_cards[2:]

    equity = 0.0

    missing_board_cards = 5 - len(board)
    opponent_cards = (num_player - 1) * 2
    cards_needed = opponent_cards + missing_board_cards

    evaluate = EvalStrength
    sample = random.sample

    for _ in range(num_simultation):

        sampled_cards = sample(
            remaining_deck,
            cards_needed
        )

        # Build complete board first
        simulation_board = board.copy()

        simulation_board.extend(
            sampled_cards[
                opponent_cards:
                opponent_cards + missing_board_cards
            ]
        )

        hero_score = evaluate(
            hole_cards + simulation_board
        )

        hero_wins = True
        ties = 0

        # Deal and evaluate opponents immediately
        for i in range(
                0,
                opponent_cards,
                2):

            opponent_score = evaluate(
                [
                    sampled_cards[i],
                    sampled_cards[i + 1]
                ] + simulation_board
            )

            if opponent_score > hero_score:
                hero_wins = False
                break

            elif opponent_score == hero_score:
                ties += 1

        if hero_wins:

            if ties == 0:
                equity += 1.0

            else:
                equity += 1.0 / (ties + 1)

    return equity

def MonteCarloEquity(
        known_cards,
        remaining_deck,
        num_player,
        num_simulation):

    equity = MonteCarloBatch(
        known_cards,
        remaining_deck,
        num_player,
        num_simulation
    )

    return equity / num_simulation