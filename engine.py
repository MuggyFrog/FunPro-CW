
import csv
import json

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

#  classes playing matches
class Match:
    """one match between two strategies {payers, histories and scores """
    def __init__(self, strategy_a, strategy_b, rounds):
        """keeps the two palyer and the number of rounds"""
        self.strategy_a = strategy_a
        self.strategy_b = strategy_b
        self.rounds = rounds
        self.history_a = []
        self.history_b = []
        self.score_a = 0
        self.score_b = 0


    def play(self):
        """plays all rounds and return scores(score_a, score_B)"""
        for round_number in range(self.rounds):
            move_a = self.strategy_a(self.history_a, self.history_b)
            move_b = self.strategy_b(self.history_b, self.history_a)
            self.score_a += payoff(move_a, move_b)
            self.score_b += payoff(move_b, move_a)
            self.history_a.append(move_a)
            self.history_b.append(move_b)
        return self.score_a, self.score_b

def run_tournament(strategies, rounds, result=None):
    """play every strategies on the tournament once and return {name: total}."""
    names = list(strategies)
    totals = {}
    for name in names:
        totals[name] = 0
    for i in range(len(names)):
        for j in range(i + 1 , len(names)):
            name_a = names[i]
            name_b = names[j]
            score_a, score_b = play_match(strategies[name_a], strategies[name_b], rounds)
            totals[name_a] += score_a
            totals[name_b] += score_b
            if result is not None:
                result.append([name_a, name_b, score_a, score_b])
    return totals


def rank_table(totals):
    """returns a list of name, total pairs then willsort from highest to lowest"""
    return sorted(totals.items(), key= lambda keyvalue:(-keyvalue[1], keyvalue[0]))


def print_league_table(totals):
    """Prints league table highest value first"""
    place = 1
    for name, total in rank_table(totals):
        print(f"{place}. {name} {total}")
        place += 1


# CSV part


def save_match_result(results, filename="matches.csv"):
    """writes one row per match to a CSV file, with main row"""
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["player_a", "player_b", "score_a", "score_b"])
        for row in results:
            writer.writerow(row)


def save_league_table(totals, filename="league_table.json"):
    """saves total dictionary to json file"""
    with open(filename, "w") as file:
        json.dump(totals, file)


def load_league_table(filename="league_table.json"):
    """open the saved totals then return {} if the file is missin or corrupt"""
    try:
        with open(filename) as file:
            return json.load(file)
    except FileNotFoundError:
        print('No saved league table yet.')
        return {}
    except json.JSONDecodeError:
        print('The league table file is corrupt and was ignored.')
        return {}

    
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
    three = {'saint': strategies['saint'], 'bandit': strategies['bandit'], 'mirror': strategies['mirror']}
    print(run_tournament(three, 10))
    print_league_table(run_tournament(strategies, 100))

    # class test
    m = Match(strategies['saint'], strategies['bandit'], 10)
    print(m.play())

    # CSV test
    results = []
    totals = run_tournament(strategies, 10, results)
    save_match_result(results)
    save_league_table(totals)
    print(load_league_table())
    print(load_league_table('missing.json'))
