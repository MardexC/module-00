# Expense Tracker - Installment 7


def print_banner():
    """Print the program banner."""
    print("=" * 40)
    print("Expense Tracker")
    print("=" * 40)


def print_menu():
    """Print the main menu options."""
    print("\nMenu:")
    print("1. Add expense")
    print("2. View expenses")
    print("3. View total and budget")
    print("4. Exit")


def print_footer(name):
    """Print the closing footer with the user's name."""
    print(f"Made by: {name} | Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax amount for a subtotal and tax percentage."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the size message for an expense amount."""
    if amount > 200:
        return "Huge expense are you sure?"
    if amount > 100:
        return "Big expense."
    if amount > 50:
        return "Moderate expense."
    return "Small expense."


def ask_number(prompt):
    """Ask until a valid number is entered and return it as a float."""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Please enter a number, e.g. 4.50")


def load_expenses():
    """Load saved expenses from expenses.csv and return them as a list."""
    expenses = []
    try:
        file = open("expenses.csv", "r")
    except FileNotFoundError:
        print("No saved expenses yet.")
        return expenses

    count = 0
    for line in file:
        cleaned = line.strip()
        if cleaned == "":
            continue
        parts = cleaned.split(",")
        if len(parts) < 3:
            continue
        item = parts[0].strip().replace(",", "")
        amount = float(parts[1].strip())
        category = parts[2].strip().lower()
        expenses.append({"item": item, "amount": amount, "category": category})
        count += 1

    file.close()
    print(f"Loaded {count} saved expenses.")
    return expenses


def save_expenses(expenses):
    """Rewrite expenses.csv with all current expenses."""
    file = open("expenses.csv", "w")
    for entry in expenses:
        file.write(f"{entry['item']},{entry['amount']},{entry['category']}\n")
    file.close()


def add_expense(expenses):
    """Prompt for an expense, append it, save to CSV, and print size message."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    record = {"item": item, "amount": amount, "category": category}
    expenses.append(record)
    save_expenses(expenses)
    print(size_message(amount))


def show_expenses(expenses):
    """Print numbered expenses or a message when none are stored."""
    if len(expenses) == 0:
        print("No expenses yet.")
        return

    index = 1
    for entry in expenses:
        print(f"{index}. {entry['item']} ({entry['category']}):\t${entry['amount']:.2f}")
        index += 1


def show_total(expenses, tax_percent, budget):
    """Print count, subtotal, tax, grand total, and budget status."""
    count = len(expenses)
    subtotal = 0.0
    for entry in expenses:
        subtotal += entry["amount"]

    tax_amount = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax_amount

    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax ({tax_percent:.1f}%):\t${tax_amount:.2f}")
    print(f"Grand total:\t${grand_total:.2f}")

    difference = budget - grand_total
    if grand_total > budget:
        print(f"Over budget by ${abs(difference):.2f}!")
    elif budget > 0 and difference <= budget * 0.10:
        print(f"Careful: only ${difference:.2f} left.")
    else:
        print(f"Within budget. ${difference:.2f} left.")


def main():
    """Run the expense tracker program."""
    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer(name)
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


main()