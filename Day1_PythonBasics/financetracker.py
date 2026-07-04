def add_income(balance):
    try:
        income = int(input("Enter Your Income: "))

        if income <= 0:
            print("Income must be greater than 0")
            return balance

        balance += income
        print(f"Income added successfully. Current Balance: {balance}")
        return balance

    except ValueError:
        print("Invalid Amount")
        return balance


def add_expense(balance):
    try:
        expense = int(input("Enter Your Expense: "))

        if expense <= 0:
            print("Expense must be greater than 0")
            return balance

        if expense > balance:
            print("Insufficient balance!")
            return balance

        balance -= expense
        print(f"Expense added successfully. Current Balance: {balance}")
        return balance

    except ValueError:
        print("Invalid Amount")
        return balance


def show_balance(balance):
    print(f"\nTotal Balance: {balance}")


def main():
    balance = 0

    while True:
        print("\n===== FINANCE TRACKER =====")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. Show Balance")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            balance = add_income(balance)

        elif choice == "2":
            balance = add_expense(balance)

        elif choice == "3":
            show_balance(balance)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


main()