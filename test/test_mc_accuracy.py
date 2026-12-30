import math
import unittest
from dataclasses import dataclass

from pokerMC import MonteCarloEquity
from pokerMC_multi import MonteCarloEquityMulti


# --------------------------------------------------
# Test card representation
# --------------------------------------------------

@dataclass(frozen=True)
class TestCard:
    value: int
    suit: str


RANKS = "23456789TJQKA"
SUITS = "cdhs"


def parse_card(text):
    if len(text) != 2:
        raise ValueError("Invalid card")

    rank, suit = text

    if rank not in RANKS or suit not in SUITS:
        raise ValueError("Invalid card")

    return TestCard(
        value=RANKS.index(rank) + 2,
        suit=suit
    )


def make_cards(card_strings):
    return [
        parse_card(card)
        for card in card_strings
    ]


FULL_DECK = [
    TestCard(value, suit)
    for value in range(2, 15)
    for suit in SUITS
]


def make_deck(known_cards):
    return [
        card for card in FULL_DECK
        if card not in known_cards
    ]


# --------------------------------------------------
# Monte Carlo accuracy tests
# --------------------------------------------------

class TestMonteCarloAccuracy(unittest.TestCase):

    def test_equity_range(self):
        known = make_cards(["As", "Ah"])
        deck = make_deck(known)

        equity = MonteCarloEquityMulti(
            known,
            deck,
            2,
            10000,
            workers=2
        )

        self.assertTrue(math.isfinite(equity))
        self.assertGreaterEqual(equity, 0.0)
        self.assertLessEqual(equity, 1.0)

    def test_single_vs_multi(self):
        known = make_cards(["As", "Ah"])
        deck = make_deck(known)

        simulations = 50000

        single = MonteCarloEquity(
            known,
            deck,
            2,
            simulations
        )

        multi = MonteCarloEquityMulti(
            known,
            deck,
            2,
            simulations,
            workers=4
        )

        self.assertAlmostEqual(
            single,
            multi,
            delta=0.03
        )

    def test_two_player_forced_tie(self):
        # Royal flush on the board.
        # Both players must tie.
        known = make_cards([
            "2c", "3d",
            "As", "Ks", "Qs", "Js", "Ts"
        ])

        deck = make_deck(known)

        equity = MonteCarloEquityMulti(
            known,
            deck,
            2,
            1000,
            workers=2
        )

        self.assertAlmostEqual(
            equity,
            0.5,
            places=10
        )

    def test_three_player_forced_tie(self):
        # Royal flush on the board.
        # All three players must tie.
        known = make_cards([
            "4c", "5d",
            "As", "Ks", "Qs", "Js", "Ts"
        ])

        deck = make_deck(known)

        equity = MonteCarloEquityMulti(
            known,
            deck,
            3,
            1000,
            workers=2
        )

        self.assertAlmostEqual(
            equity,
            1 / 3,
            places=10
        )

    def test_forced_win(self):
        # Hero has an unbeatable royal flush.
        # The board itself is not a royal flush.
        known = make_cards([
            "As", "Ks",
            "Qs", "Js", "Ts", "2c", "3d"
        ])

        deck = make_deck(known)

        equity = MonteCarloEquityMulti(
            known,
            deck,
            2,
            1000,
            workers=2
        )

        self.assertAlmostEqual(
            equity,
            1.0,
            places=10
        )

    def test_more_simulations_consistency(self):
        known = make_cards(["As", "Ah"])
        deck = make_deck(known)

        small = MonteCarloEquityMulti(
            known,
            deck,
            2,
            10000,
            workers=2
        )

        large = MonteCarloEquityMulti(
            known,
            deck,
            2,
            100000,
            workers=4
        )

        self.assertAlmostEqual(
            small,
            large,
            delta=0.04
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)