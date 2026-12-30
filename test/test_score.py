import unittest
from dataclasses import dataclass
from itertools import permutations

from score import EvalStrength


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


def make_cards(*cards):
    return [parse_card(card) for card in cards]


class TestScore(unittest.TestCase):

    def score(self, *cards):
        return EvalStrength(make_cards(*cards))

    def test_hand_categories(self):
        hands = [
            # High card
            ("As", "Kd", "9c", "7h", "3s"),

            # One pair
            ("As", "Ad", "9c", "7h", "3s"),

            # Two pair
            ("As", "Ad", "9c", "9h", "3s"),

            # Three of a kind
            ("As", "Ad", "Ac", "9h", "3s"),

            # Straight
            ("9s", "8d", "7c", "6h", "5s"),

            # Flush
            ("As", "Js", "9s", "6s", "3s"),

            # Full house
            ("As", "Ad", "Ac", "9h", "9s"),

            # Four of a kind
            ("As", "Ad", "Ac", "Ah", "9s"),

            # Straight flush
            ("9s", "8s", "7s", "6s", "5s"),
        ]

        scores = [
            EvalStrength(make_cards(*hand))
            for hand in hands
        ]

        self.assertEqual(scores, sorted(scores))
        self.assertEqual(len(set(scores)), 9)

    def test_royal_flush(self):
        royal = self.score(
            "As", "Ks", "Qs", "Js", "Ts"
        )

        lower_straight_flush = self.score(
            "Ks", "Qs", "Js", "Ts", "9s"
        )

        self.assertGreater(
            royal,
            lower_straight_flush
        )

    def test_ace_low_straight(self):
        wheel = self.score(
            "As", "2d", "3c", "4h", "5s"
        )

        six_high = self.score(
            "2s", "3d", "4c", "5h", "6s"
        )

        self.assertGreater(six_high, wheel)

    def test_pair_kickers(self):
        stronger = self.score(
            "As", "Ad", "Ks", "9c", "3h"
        )

        weaker = self.score(
            "Ah", "Ac", "Qs", "9d", "3c"
        )

        self.assertGreater(stronger, weaker)

    def test_two_pair_kickers(self):
        stronger = self.score(
            "As", "Ad", "Ks", "Kd", "Qh"
        )

        weaker = self.score(
            "Ah", "Ac", "Kh", "Kc", "Jh"
        )

        self.assertGreater(stronger, weaker)

    def test_full_house_ranking(self):
        stronger = self.score(
            "As", "Ad", "Ac", "2h", "2s"
        )

        weaker = self.score(
            "Ks", "Kd", "Kc", "Qh", "Qs"
        )

        self.assertGreater(stronger, weaker)

    def test_seven_card_best_hand(self):
        seven_cards = self.score(
            "As", "Ks", "Qs", "Js", "Ts",
            "2c", "3d"
        )

        royal_flush = self.score(
            "As", "Ks", "Qs", "Js", "Ts"
        )

        self.assertEqual(
            seven_cards,
            royal_flush
        )

    def test_seven_card_full_house(self):
        seven_cards = self.score(
            "As", "Ad", "Ac",
            "Ks", "Kd", "Kc", "2h"
        )

        best_five = self.score(
            "As", "Ad", "Ac", "Ks", "Kd"
        )

        self.assertEqual(
            seven_cards,
            best_five
        )

    def test_card_order_independence(self):
        cards = make_cards(
            "As", "Ks", "Qs", "Js", "Ts"
        )

        expected = EvalStrength(cards)

        for arrangement in permutations(cards):
            self.assertEqual(
                EvalStrength(list(arrangement)),
                expected
            )

    def test_equal_hands(self):
        hand_one = self.score(
            "As", "Kd", "Qc", "Jh", "9s"
        )

        hand_two = self.score(
            "Ah", "Kc", "Qd", "Js", "9h"
        )

        self.assertEqual(
            hand_one,
            hand_two
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)