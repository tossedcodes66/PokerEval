import math

def CallEV(equity, current_pot, risk_amount):

    return (equity * (current_pot + risk_amount) - risk_amount)

def PotOdds(current_pot, risk_amount):

    return (risk_amount / (current_pot + risk_amount))

def MaxProfitableRaise(equity, current_pot, calling_cost, stack):
    if not math.isfinite(equity) or not 0 <= equity <= 1:
        raise ValueError("Invalid equity")

    if not math.isfinite(current_pot) or current_pot < 0:
        raise ValueError("Invalid pot")

    if not isinstance(calling_cost, int) or calling_cost < 0:
        raise ValueError("Invalid calling cost")

    if not isinstance(stack, int) or stack < 0:
        raise ValueError("Invalid stack")

    if calling_cost > stack:
        return 0

    # Maximum additional raise affordable after calling
    available_raise = stack - calling_cost

    # EV before any additional raise
    base_ev = equity * current_pot - (1 - equity) * calling_cost

    # Each additional raised chip changes EV by (2 * equity - 1)
    if equity >= 0.5:
        return available_raise if base_ev >= 0 else 0

    # If even calling is unprofitable, no profitable raise exists
    if base_ev < 0:
        return 0

    max_raise = math.floor(base_ev / (1 - 2 * equity) + 1e-9)

    return min(max_raise, available_raise)