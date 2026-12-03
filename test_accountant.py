from characters import detective, bully
from engine import play_match
from strategy_loader import load_strategies


def changed(my_moves, their_moves):

    if len(their_moves) == 0:
        return "C"
    his_ds = their_moves.count("D")
    my_ds = my_moves.count("D")
    debt = his_ds - my_ds
    if his_ds >= 1 and debt > 0:
        return "D"
    return "C"


bandit = load_strategies()['bandit']
print(play_match(changed, detective, 103))
print(play_match(changed, bandit, 104))
print(play_match(changed, bully, 108))