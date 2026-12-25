import unittest
from unittest.mock import patch

from decision import (
    CallEV,
    PotOdds,
    MaxProfitableRaise,
)

from pokerMC_multi import MonteCarloEquityMulti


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
        # Raise is additional chips beyond the call.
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

        result = MaxProfitableRaise(
            equity, pot, call, stack
        )

        def raise_ev(raise_amount):
            return (
                equity * pot
                - (1 - equity) * call
                + (2 * equity - 1) * raise_amount
            )

        self.assertGreaterEqual(
            raise_ev(result), -1e-9
        )

        self.assertLess(
            raise_ev(result + 1), 0
        )

    def test_raise_respects_stack(self):
        result = MaxProfitableRaise(
            0.6, 400, 50, 200
        )

        self.assertEqual(result, 150)
        self.assertLessEqual(result + 50, 200)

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


class FakeFuture:

    def __init__(self, result):
        self._result = result

    def result(self):
        return self._result


class FakeExecutor:

    submitted_tasks = []

    def __init__(self, max_workers):
        self.max_workers = max_workers

    def __enter__(self):
        FakeExecutor.submitted_tasks = []
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def submit(self, function, *args):
        FakeExecutor.submitted_tasks.append(args)

        simulations = args[3]

        # Pretend every simulation contributes 0.4 equity.
        return FakeFuture(simulations * 0.4)


class TestMonteCarloMulti(unittest.TestCase):

    def test_simulation_distribution(self):
        with patch(
            "pokerMC_multi.ProcessPoolExecutor",
            FakeExecutor
        ):
            result = MonteCarloEquityMulti(
                known_cards=[],
                remaining_deck=[],
                num_player=2,
                num_simulations=10,
                workers=3,
            )

        counts = [
            task[3]
            for task in FakeExecutor.submitted_tasks
        ]

        self.assertEqual(counts, [4, 3, 3])
        self.assertEqual(sum(counts), 10)
        self.assertAlmostEqual(result, 0.4)

    def test_equal_distribution(self):
        with patch(
            "pokerMC_multi.ProcessPoolExecutor",
            FakeExecutor
        ):
            result = MonteCarloEquityMulti(
                [], [], 2, 12, workers=4
            )

        counts = [
            task[3]
            for task in FakeExecutor.submitted_tasks
        ]

        self.assertEqual(counts, [3, 3, 3, 3])
        self.assertAlmostEqual(result, 0.4)

    def test_single_worker(self):
        with patch(
            "pokerMC_multi.ProcessPoolExecutor",
            FakeExecutor
        ):
            result = MonteCarloEquityMulti(
                [], [], 2, 10, workers=1
            )

        counts = [
            task[3]
            for task in FakeExecutor.submitted_tasks
        ]

        self.assertEqual(counts, [10])
        self.assertAlmostEqual(result, 0.4)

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