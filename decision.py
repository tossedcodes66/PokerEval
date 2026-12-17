def CallEV(equity, current_pot, call_amount):

    return (
        equity *
        (current_pot + call_amount)
        - call_amount
    )

def PotOdds(
        current_pot,
        call_amount):

    return (
        call_amount /
        (current_pot + call_amount)
    )
