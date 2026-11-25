def payoff(my_move, their_move):
    """Return my points for one round """
    points = {("C", "C"): 3, ("C", "D"): 0, ("D", "C"): 5, ("D", "D"): 1}
    return points[(my_move, their_move)]

if __name__ == "_main_":
    print(payoff("C", "C"))
    print(payoff("C", "D"))
    print(payoff("D", "C"))
    print(payoff("D", "D"))
    