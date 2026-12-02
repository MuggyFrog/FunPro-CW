# the menu program

from engine import (load_league_table, print_league_table,
                    run_tournament, save_league_table,
                    save_match_result, Match)
from strategy_loader import load_strategies

def ask_number(prompt, low, high):
    """asks until user write int  between low and high """
    while True:
        answer = input(prompt)
        if answer.isdigit() and low <= int(answer) <= high:
            return int(answer)
        print(f'Please type a number from {low} to {high}."')
def ask_strategy(prompt, strategies):
    """ask until the user type the name of leaded strategy"""
    while True:
        name = input(prompt).strip()
        if name in strategies:
            return name
        else:
            print("Unknown strategy choose from strategy folder")

def main():
    """keep menu until the user choose quit"""
    strategies = load_strategies()
    totals = load_league_table()
    while True:
        print()
        print('1. Run a tournament')
        print('2. View the league table')
        print('3. Play one match')
        print('4. Quit')
        choice = ask_number('Choose 1-4: ',1, 4)
        if choice == 4:
            print('Goodbye')
            break
        elif choice == 1:
            rounds = ask_number("How many rounds (1-1000)?", 1, 1000)
            result = []
            totals = run_tournament(strategies, rounds, result)
            print_league_table(totals)
            save_league_table(totals)
            save_match_result(result)
            print("Saved league_table.json and matches.csv")
        elif choice == 2:
            if len(totals) == 0:
                print("No league table yet. Run a tournament first.")
            else:
                print_league_table(totals)
        elif choice == 3:
            name_a = ask_strategy("First strategy:", strategies)
            name_b = ask_strategy("Second strategy:", strategies)
            rounds = ask_number("How many rounds (1-1000)?", 1, 1000)
            match = Match(strategies[name_a], strategies[name_b], rounds)
            score_a, score_b = match.play()
            print(f'{name_a} {score_a} : {score_b} {name_b}')


if __name__ == '__main__':
    main()
