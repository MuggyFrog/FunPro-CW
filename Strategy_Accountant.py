def strategy(my_moves, their_moves):
    """Accountant: plays C first. Forgives the first D.
    After 2 Ds in total, plays D until the debt is paid.
    Debt = opponent's Ds - my Ds.
    """
    if len(their_moves) == 0:
        return "C"
    his_ds = their_moves.count("D")
    my_ds = my_moves.count("D")
    debt = his_ds - my_ds
    if his_ds >= 2 and debt > 0:
        return "D"
    return "C"