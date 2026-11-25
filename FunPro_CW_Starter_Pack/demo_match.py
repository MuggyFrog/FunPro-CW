"""A complete Prisoner's Dilemma match in one short script.

Run it with:  python demo_match.py

This is your starting point, not your solution. Everything here is written
in one block. Your coursework turns it into proper functions:
payoff(), play_match(), your strategies in strategies/, and so on.
"""

import random

ROUNDS = 5

# Points for (my move, their move): what I get.
POINTS = {("C", "C"): 3, ("C", "D"): 0, ("D", "C"): 5, ("D", "D"): 1}

history_a = []      # moves played so far by player A
history_b = []      # moves played so far by player B
score_a = 0
score_b = 0

print("Round  A  B   A gets  B gets")
for round_number in range(1, ROUNDS + 1):
    # Player A: cooperates first, then copies B's last move.
    if len(history_b) == 0:
        move_a = "C"
    else:
        move_a = history_b[-1]

    # Player B: picks at random.
    move_b = random.choice(["C", "D"])

    points_a = POINTS[(move_a, move_b)]
    points_b = POINTS[(move_b, move_a)]
    score_a += points_a
    score_b += points_b
    history_a.append(move_a)
    history_b.append(move_b)
    print(f"{round_number:>5}  {move_a}  {move_b}   {points_a:>6}  {points_b:>6}")

print(f"Total        {score_a:>9}  {score_b:>6}")
