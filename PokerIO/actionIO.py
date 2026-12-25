from Evaluation.decision import RemainingProfitableCall

ACTIONS = {
    1: "CALL/CHECK",
    2: "RAISE",
    3: "FOLD"
}

#Input options for action
def inputPlayerAction():
    while True:

        try:
            print(
                "\nChoose your action choice:\n"
                "(1) Call/Check\n"
                "(2) Raise\n"
                "(3) Fold"
            )

            choice = int(input("Enter your choice 1-3: "))

            if 1 <= choice <= 3:
                return choice

        except ValueError as error:
            print("Please enter a valid choice from 1 to 3.")

#How player action affects on table chips
def PlayerAction(on_table, calling_cost, equity, current_pot):
    stack = on_table[0]
    bet_ammount = on_table[1]

    choice = inputPlayerAction()
    action = ACTIONS[choice]

    if action == "CALL/CHECK":

        if calling_cost == 0:
            print("You check.")

            return [stack, bet_ammount]

        bet_ammount += calling_cost

        return [stack, bet_ammount]

    if action == "RAISE":

        maximum_raise = RemainingProfitableCall(equity, current_pot, bet_ammount)

        print("You raise.")
        print(f"Maximum profitable raise: {maximum_raise}")

        actual_raise = inputRaise(stack)

        bet_ammount += actual_raise

        return [stack, bet_ammount]

    if action == "FOLD":

        print("You fold.")

        return [stack, 0]

#Function to input raise
def inputRaise(stack):

    while True:

        try:
            actual_raise = int(input("Enter raise to bet: "))

            if actual_raise <= stack:
                return actual_raise

            print("The bet ammount cannot be more than the stack available. ")

        except ValueError:
            print("Please enter a valid raise.")