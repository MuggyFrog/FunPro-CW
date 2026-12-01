# the menu program

from engine import load_league_table, print_league_table


def ask_number(prompt, low, high):
    """asks until user write int  between low and high """
    while True:
        answer = input(prompt)
        if answer.isdigit() and low <= int(answer) <= high:
            return int(answer)
        print(f'Please type a number from {low} to {high}."')


def main():
    """keep menu until the user choose quit"""
    totals = load_league_table()
    while True:
        print()
        print('1. Run a tournament')
        print('2. View the legue table')
        print('3. Play one match')
        print('4. Quit')
        choice = ask_number('Choose 1-4: ',1, 4)
        if choice == 4:
            print('Goodbye')
            break
        else:
            print('Not ready yet.')

if __name__ == '__main__':
    main()
