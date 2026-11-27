from FoP.CourseWork.strategies import bandit, mirror, saint, grudge


def payoff(my_move, their_move):
    """Return my points for one round"""
    points = {("C", "C"): 3, ("C", "D"): 0, ("D", "C"): 5, ("D", "D"): 1}
    return points[(my_move, their_move)]


def play_match(strategy_a, strategy_b, rounds):
    """play whole match and return, counts rounds and keeps score history"""
    history_a = []
    history_b = []
    score_a = 0
    score_b = 0
    for round_number in range(rounds):
        move_a = strategy_a(history_a, history_b)
        move_b = strategy_b(history_b, history_a)
        score_a += payoff(move_a, move_b)
        score_b += payoff(move_b, move_a)
        history_a.append(move_a)
        history_b.append(move_b)
    return score_a, score_b


if __name__ == "__main__":
    print(payoff("C", "C"))
    print(payoff("C", "D"))
    print(payoff("D", "C"))
    print(payoff("D", "D"))

    from characters import detective, forgiver
    print(play_match(detective, forgiver, 10))

    from strategy_loader import load_strategies
    strategies = load_strategies()
    print(list(strategies))
    print(play_match(strategies['mirror'], strategies['bandit'], 10))
    print(play_match(strategies["mirror"], strategies["bandit"], 10))

    print(strategies['grudge'](['C', 'C', 'C' ], ["C", "D", "C"]))
    print(play_match(strategies['grudge'], detective, 10))
    print(play_match(strategies['coin'], detective, 10))
