from decision import MaxProfitableRaise

ACTIONS = {
    1: "CALL/CHECK",
    2: "RAISE",
    3: "FOLD"
}


def inputPlayerAction():
    while True:
        try:
            print(
                "Choose your action:\n"
                "(1) Call/Check\n"
                "(2) Raise\n"
                "(3) Fold"
            )

            choice = int(input("Enter your choice 1-3: "))

            if choice in ACTIONS:
                return choice

            print("Please enter a valid choice from 1 to 3.")

        except ValueError:
            print("Please enter a valid integer.")


def inputRaise(available_raise):
    while True:
        try:
            actual_raise = int(
                input("Enter additional raise amount: ")
            )

            if 0 < actual_raise <= available_raise:
                return actual_raise

            print(
                f"Raise must be between 1 and "
                f"{available_raise}."
            )

        except ValueError:
            print("Please enter a valid integer.")


def PlayerAction(stack,bet_ammount, calling_cost, equity, current_pot):
    if calling_cost < 0:
        raise ValueError("Calling cost cannot be negative.")

    if calling_cost > stack:
        print("Calling cost exceeds remaining stack.")

    print(
        f"\nStack: {stack}\n"
        f"Current bet ammount: {bet_ammount}\n"
        f"Calling cost: {calling_cost}\n"
    )

    while True:
        choice = inputPlayerAction()
        action = ACTIONS[choice]

        if action == "CALL/CHECK":
            if calling_cost == 0:
                print("\nYou check.")
                return stack,bet_ammount, action

            if calling_cost > stack:
                print("\nInsufficient stack to call.")
                continue

            stack -= calling_cost
            bet_ammount += calling_cost

            print(f"\nYou call {calling_cost}.")
            return stack,bet_ammount, action

        if action == "RAISE":
            if calling_cost >= stack:
                print("\nInsufficient stack to raise.")
                continue

            maximum_raise = MaxProfitableRaise(
                equity,
                current_pot,
                calling_cost,
                stack
            )

            available_raise = stack - calling_cost

            print(
                f"Maximum suggested raise under the "
                f"EV model: {maximum_raise}"
            )

            actual_raise = inputRaise(available_raise)

            total_cost = calling_cost + actual_raise

            stack -= total_cost
            bet_ammount += total_cost

            print(
                f"\nYou call {calling_cost} and "
                f"raise an additional {actual_raise}."
            )

            return stack,bet_ammount, action

        if action == "FOLD":
            print("\nYou fold.")
            return stack,bet_ammount, action

def OpponentRaised():
    while True:
        answer = input("Did the opponent raise? (y/n): ").strip().lower()

        if answer in ("y", "yes"):
            return True
        elif answer in ("n", "no"):
            return False

        print("Invalid input. Please enter y or n.")

def allOpponentsFolded():
    while True:
        answer = input("Did all opponents fold? (y/n): ").strip().lower()

        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False