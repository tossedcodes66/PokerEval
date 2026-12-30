# PokerEval

A command-line Texas Hold'em assistant written in Python. It estimates your equity with a Monte Carlo simulation, then shows pot odds, expected value and a suggested maximum raise on each betting street.

## Features

- Equity estimates for preflop, flop, turn and river
- Custom hand evaluator, including kickers and the A-2-3-4-5 straight
- Parallel simulation across CPU cores using `ProcessPoolExecutor`
- Simulation count calibrated to your machine and a target run time
- Tracking of your bank and stack between hands

## Requirements

- Python 3.7 or later
- No third-party packages needed to run the program

## How to run

From the project folder:

```bash
python main.py
```

## How to use

1. Enter a target simulation time in seconds and the number of players.
2. Wait for calibration, then enter your bank and the stack you're taking to the table.
3. Enter your two hole cards.
4. On each street, enter the call amount, number of players and pot size.
5. Choose to call/check, raise or fold.
6. Say whether an opponent raised, then add community cards as they're dealt.
7. When the hand ends without you folding, enter the chips you won.

### Card format

Type the rank, then the suit.

| Ranks | Suits |
|---|---|
| `2`-`9`, `T` or `10`, `J`, `Q`, `K`, `A` | `S` spades, `H` hearts, `D` diamonds, `C` clubs |

Examples: `AS`, `10H`, `KD`. Input is not case-sensitive.

## How it works

For each simulation, the program deals random cards to the opponents and completes the board. It scores every hand and counts a win as 1 and a tie as an equal share. Equity is the average over all simulations.

## Project structure

| File | Purpose |
|---|---|
| `main.py` | Entry point |
| `pokersim.py` | Game flow |
| `actionIO.py` | Player and opponent actions |
| `deckIO.py` | Cards, deck and card input |
| `StackIO.py` | Bank, stack, call and pot input |
| `score.py` | Hand evaluator |
| `pokerMC.py` | Monte Carlo simulation |
| `pokerMC_multi.py` | Parallel simulation |
| `performance.py` | Calibration |
| `decision.py` | EV, pot odds and raise suggestion |

## Limitations

- Opponents are assumed to hold random cards.
- The raise suggestion assumes a single opponent who always calls.
- Side pots and blinds are not modelled, and winnings are entered manually.
- Calibration takes at least 2 seconds per run, and the target time is approximate.
