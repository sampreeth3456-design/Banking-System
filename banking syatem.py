"""
BANKING SYSTEM
--------------
A simple console-based banking system built using core Python
data structures:

  - LIST of dictionaries  -> stores all bank accounts
  - DICTIONARY            -> stores one account's details
  - TUPLE                 -> stores each transaction (immutable record)
  - STRING                -> formatting menus, statements, messages

No classes/OOP used on purpose, so the data-structure logic stays visible.
"""

# ---------------------------------------------------------
# GLOBAL DATA STORE
# ---------------------------------------------------------
# accounts is a LIST. Each element is a DICTIONARY representing one account.
accounts = []

# Keeps track of the next account number to assign
next_account_number = 1001


# ---------------------------------------------------------
# CORE FUNCTIONS
# ---------------------------------------------------------

def create_account():
    """Create a new bank account and add it to the accounts list."""
    global next_account_number

    name = input("Enter account holder name: ").strip()
    if name == "":
        print(">> Name cannot be empty.\n")
        return

    try:
        initial_deposit = float(input("Enter initial deposit amount: "))
        if initial_deposit < 0:
            print(">> Initial deposit cannot be negative.\n")
            return
    except ValueError:
        print(">> Invalid amount entered.\n")
        return

    # One account = one dictionary
    account = {
        "acc_no": next_account_number,
        "name": name,
        "balance": initial_deposit,
        "transactions": []  # list of tuples: (type, amount, balance_after)
    }

    if initial_deposit > 0:
        account["transactions"].append(("OPENING DEPOSIT", initial_deposit, initial_deposit))

    accounts.append(account)
    print(f"\n>> Account created successfully! Your account number is {next_account_number}\n")
    next_account_number += 1


def find_account(acc_no):
    """Search the accounts list for a matching account number. Returns dict or None."""
    for acc in accounts:
        if acc["acc_no"] == acc_no:
            return acc
    return None


def deposit():
    """Deposit money into an account."""
    acc_no = get_account_number_input()
    account = find_account(acc_no)

    if account is None:
        print(">> Account not found.\n")
        return

    try:
        amount = float(input("Enter amount to deposit: "))
        if amount <= 0:
            print(">> Deposit amount must be positive.\n")
            return
    except ValueError:
        print(">> Invalid amount entered.\n")
        return

    account["balance"] += amount
    # Record as a TUPLE: (transaction_type, amount, balance_after)
    account["transactions"].append(("DEPOSIT", amount, account["balance"]))

    print(f">> Deposit successful. New balance: {account['balance']:.2f}\n")


def withdraw():
    """Withdraw money from an account."""
    acc_no = get_account_number_input()
    account = find_account(acc_no)

    if account is None:
        print(">> Account not found.\n")
        return

    try:
        amount = float(input("Enter amount to withdraw: "))
        if amount <= 0:
            print(">> Withdrawal amount must be positive.\n")
            return
    except ValueError:
        print(">> Invalid amount entered.\n")
        return

    if amount > account["balance"]:
        print(">> Insufficient balance.\n")
        return

    account["balance"] -= amount
    account["transactions"].append(("WITHDRAW", amount, account["balance"]))

    print(f">> Withdrawal successful. New balance: {account['balance']:.2f}\n")


def check_balance():
    """Display the current balance of an account."""
    acc_no = get_account_number_input()
    account = find_account(acc_no)

    if account is None:
        print(">> Account not found.\n")
        return

    print(f">> Account Holder: {account['name']}")
    print(f">> Current Balance: {account['balance']:.2f}\n")


def print_statement():
    """Print the full transaction history (list of tuples) for an account."""
    acc_no = get_account_number_input()
    account = find_account(acc_no)

    if account is None:
        print(">> Account not found.\n")
        return

    print(f"\n----- STATEMENT for {account['name']} (A/C: {account['acc_no']}) -----")
    if not account["transactions"]:
        print("No transactions yet.")
    else:
        print(f"{'Type':<18}{'Amount':>12}{'Balance After':>16}")
        print("-" * 46)
        for txn_type, amount, balance_after in account["transactions"]:
            print(f"{txn_type:<18}{amount:>12.2f}{balance_after:>16.2f}")
    print("-" * 46 + "\n")


def list_all_accounts():
    """List a summary of every account in the bank."""
    if not accounts:
        print(">> No accounts yet.\n")
        return

    print("\n----- ALL ACCOUNTS -----")
    print(f"{'Acc No':<10}{'Name':<20}{'Balance':>12}")
    print("-" * 42)
    for acc in accounts:
        print(f"{acc['acc_no']:<10}{acc['name']:<20}{acc['balance']:>12.2f}")
    print("-" * 42 + "\n")


def get_account_number_input():
    """Helper to safely read an account number from the user."""
    try:
        return int(input("Enter account number: "))
    except ValueError:
        return -1  # will simply not match any real account


# ---------------------------------------------------------
# MENU / MAIN PROGRAM LOOP
# ---------------------------------------------------------

def print_menu():
    menu = """
==============================
       BANKING SYSTEM
==============================
1. Create Account
2. Deposit
3. Withdraw
4. Check Balance
5. Print Statement
6. List All Accounts
7. Exit
==============================
"""
    print(menu)


def main():
    while True:
        print_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            create_account()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            check_balance()
        elif choice == "5":
            print_statement()
        elif choice == "6":
            list_all_accounts()
        elif choice == "7":
            print("Thank you for using the Banking System. Goodbye!")
            break
        else:
            print(">> Invalid choice, please try again.\n")


if __name__ == "__main__":
    main()
