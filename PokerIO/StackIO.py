#This function allows us to input the bank amount
def inputBank():

    while True:
        try:
            bank = int(input("Enter bank amount: "))

            if bank > 0:
                return bank

            print("Must be a positive amount")

        except ValueError:
            print("Please enter a valid bank amount")

#This function allows us to input the stack
def inputStack(bank):

    while True:
        try:
            stack = int(input("Enter stack amount: "))

            if stack > 0 and stack <= bank:
                return stack

            print("Must be a postive amount")

        except ValueError:
            print("Please enter a valid stack amount")

#This function allows us to input the call amount for each bet
def inputCallAmount(stack):

    while True:
        try:
            call_amount = int(input("Enter call amount: "))

            if 0 <= call_amount <= stack:
                return call_amount

            print("Must be a positive amount")

        except ValueError:
            print("Please enter a valid call")

#This function allows us to input the pot ammount for each bet
def inputPotSize():

    while True:
        try:
            current_pot = int(input("Enter current pot size: "))

            if current_pot > 0:
                return current_pot

            print("Must be a positive amount")

        except ValueError:
            print("Please enter a valid pot size")

def outputTable(on_table):
    stack = on_table[0]
    bet_ammount = on_table[1]

    print(f"Stack available: {stack}")
    print(f"Bet ammount: {bet_ammount}")