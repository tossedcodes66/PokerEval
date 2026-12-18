def CallEV(equity, current_pot, risk_amount):

    return (equity * (current_pot + risk_amount) - risk_amount)

def PotOdds(current_pot, risk_amount):

    return (risk_amount / (current_pot + risk_amount))

def RemainingProfitableCall(equity, current_pot, risk_amount):
    if not 0 <= equity <= 1:
        raise ValueError("Invalid equity")

    if current_pot < 0:
        raise ValueError("Invalid pot")

    if equity == 1:
        return float("inf")

    return ((equity * current_pot // (1 - equity)) - risk_amount)