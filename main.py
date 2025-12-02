import random

# -----------------------------
# Configuration / Constants
# -----------------------------

MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLS = 3

SYMBOL_COUNT = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8
}

SYMBOL_VALUE = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2
}

# -----------------------------
# Core Game Logic
# -----------------------------

def check_winnings(columns, lines, bet, values):
    """
    Check winnings for the selected number of lines.
    Returns total winnings and list of winning line numbers.
    """
    winnings = 0
    winning_lines = []

    for line in range(lines):
        symbol = columns[0][line]

        # Check if the same symbol appears in the same row across all columns
        for column in columns:
            if column[line] != symbol:
                break
        else:
            winnings += values[symbol] * bet
            winning_lines.append(line + 1)

    return winnings, winning_lines


def get_slot_machine_spin(rows, cols, symbols):
    """
    Generate random slot machine columns with weighted symbols.
    """
    all_symbols = []
    for symbol, count in symbols.items():
        all_symbols.extend([symbol] * count)

    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]

        for _ in range(rows):
            chosen = random.choice(current_symbols)
            current_symbols.remove(chosen)
            column.append(chosen)

        columns.append(column)

    return columns


def print_slot_machine(columns):
    """Print the slot machine output in a row-column format."""
    for row in range(len(columns[0])):
        row_values = " | ".join(column[row] for column in columns)
        print(row_values)


# -----------------------------
# User Input Functions
# -----------------------------

def deposit():
    """Ask the user for deposit amount and return it."""
    while True:
        amount = input("What would you like to deposit? $")

        if amount.isdigit() and int(amount) > 0:
            return int(amount)

        print("Please enter a valid positive amount.")


def get_number_of_lines():
    """Ask the user for number of lines to bet on."""
    while True:
        lines = input(f"Enter number of lines to bet on (1-{MAX_LINES}): ")

        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                return lines

        print("Please enter a valid line number.")


def get_bet():
    """Ask the user for bet amount per line."""
    while True:
        amount = input(f"What would you like to bet on each line? (${MIN_BET}-{MAX_BET}): ")

        if amount.isdigit():
            amount = int(amount)
            if MIN_BET <= amount <= MAX_BET:
                return amount

        print("Invalid bet amount.")


# -----------------------------
# Game Loop
# -----------------------------

def spin(balance):
    """
    Perform a game spin:
    - Ask for lines and bet
    - Generate slot spin
    - Calculate winnings
    - Return balance change
    """
    lines = get_number_of_lines()

    while True:
        bet = get_bet()
        total_bet = bet * lines

        if total_bet <= balance:
            break

        print(f"Not enough balance. Your current balance is ${balance}.")

    print(f"You are betting ${bet} on {lines} lines. Total bet: ${total_bet}")

    slots = get_slot_machine_spin(ROWS, COLS, SYMBOL_COUNT)
    print_slot_machine(slots)

    winnings, winning_lines = check_winnings(slots, lines, bet, SYMBOL_VALUE)

    print(f"You won: ${winnings}")
    if winning_lines:
        print("Winning lines:", *winning_lines)
    else:
        print("No winning lines this time!")

    return winnings - total_bet


def main():
    """Main game loop."""
    balance = deposit()

    while True:
        print(f"\nCurrent balance: ${balance}")

        user_input = input("Press Enter to play (q to quit): ").lower()
        if user_input == "q":
            break

        balance += spin(balance)

    print(f"\nYou left with ${balance}. Thanks for playing!")


if __name__ == "__main__":
    main()
