import math
import unittest

from Evaluation.decision import (
    CallEV,
    PotOdds,
    MaxProfitableRaise,
)
from Evaluation.pokerMC_multi import MonteCarloEquityMulti


class TestDecision(unittest.TestCase):

    def test_call_ev(self):
        cases = [
            (0.2, 400, 100, 0),
            (0.5, 400, 100, 150),
            (0.0, 400, 100, -100),
            (1.0, 400, 100, 400),
        ]

        for equity, pot, risk, expected in cases:
            with self.subTest(equity=equity, pot=pot, risk=risk):
                result = CallEV(equity, pot, risk)
                self.assertAlmostEqual(result, expected)

    def test_pot_odds(self):
        cases = [
            (400, 100, 0.2),
            (300, 100, 0.25),
            (100, 100, 0.5),
        ]

        for pot, risk, expected in cases:
            with self.subTest(pot=pot, risk=risk):
                result = PotOdds(pot, risk)
                self.assertAlmostEqual(result, expected)

    def test_max_profitable_raise(self):
        # Raise means additional chips beyond the calling cost.
        cases = [
            (0.4, 400, 50, 1000, 650),
            (0.6, 400, 50, 1000, 950),
            (0.2, 400, 50, 1000, 83),
            (0.4, 400, 50, 200, 150),
            (0.4, 400, 500, 1000, 0),
            (0.4, 400, 1100, 1000, 0),
            (1.0, 400, 50, 1000, 950),
        ]

        for equity, pot, call, stack, expected in cases:
            with self.subTest(
                equity=equity,
                pot=pot,
                call=call,
                stack=stack,
            ):
                result = MaxProfitableRaise(
                    equity, pot, call, stack
                )
                self.assertEqual(result, expected)
                self.assertIsInstance(result, int)

    def test_raise_ev_boundary(self):
        equity = 0.4
        pot = 400
        call = 50
        stack = 1000

        max_raise = MaxProfitableRaise(
            equity, pot, call, stack
        )

        def raise_ev(raise_amount):
            return (
                equity * pot
                - (1 - equity) * call
                + (2 * equity - 1) * raise_amount
            )

        self.assertGreaterEqual(
            raise_ev(max_raise), -1e-9
        )
        self.assertLess(
            raise_ev(max_raise + 1), 0
        )

    def test_raise_respects_stack(self):
        equity = 0.6
        pot = 400
        call = 50
        stack = 200

        result = MaxProfitableRaise(
            equity, pot, call, stack
        )

        self.assertEqual(result, 150)
        self.assertLessEqual(result + call, stack)

    def test_invalid_raise_inputs(self):
        cases = [
            (-0.1, 400, 50, 1000),
            (1.1, 400, 50, 1000),
            (float("nan"), 400, 50, 1000),
            (float("inf"), 400, 50, 1000),
            (0.4, -100, 50, 1000),
            (0.4, float("inf"), 50, 1000),
            (0.4, 400, -50, 1000),
            (0.4, 400, 50, -100),
        ]

        for args in cases:
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    MaxProfitableRaise(*args)


class TestMonteCarloMulti(unittest.TestCase):

    def test_zero_simulations(self):
        with self.assertRaises(ValueError):
            MonteCarloEquityMulti(
                [], [], 2, 0, workers=2
            )

    def test_negative_simulations(self):
        with self.assertRaises(ValueError):
            MonteCarloEquityMulti(
                [], [], 2, -100, workers=2
            )

    def test_zero_workers(self):
        with self.assertRaises(ValueError):
            MonteCarloEquityMulti(
                [], [], 2, 100, workers=0
            )

    def test_negative_workers(self):
        with self.assertRaises(ValueError):
            MonteCarloEquityMulti(
                [], [], 2, 100, workers=-1
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)