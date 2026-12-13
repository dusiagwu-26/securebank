
from decimal import Decimal, InvalidOperation
from auth import register, login

# SecureBank Version 3
accounts = {}
def initialize_account(username):
    if username not in accounts:
        accounts[username] = {
            "balance": Decimal("1000.00"),
            "transactions": []
        }

def get_amount():
    """Read and validate a positive dollar amount."""
    try:
        amount = Decimal(input("Enter amount: $"))

        if not amount.is_finite():
            print("Invalid amount.")
            return None

        if amount <= 0:
            print("Amount must be greater than zero.")
            return None

        if amount.as_tuple().exponent < -2:
            print("Use no more than two decimal places.")
            return None

        return amount.quantize(Decimal("0.01"))

    except InvalidOperation:
        print("Please enter a valid number.")
        return None


def check_balance(username):
    balance = accounts[username]["balance"]
    print(f"Current balance: ${balance:.2f}")
    


def deposit(username):
    amount = get_amount()

    if amount is None:
        return

    accounts[username]["balance"] += amount
    accounts[username]["transactions"].append(
        f"Deposit: +${amount:.2f}"
    )

    print(f"Successfully deposited ${amount:.2f}")
    


def withdraw(username):
    amount = get_amount()

    if amount is None:
        return

    if amount > accounts[username]["balance"]:
        print("Transaction denied: Insufficient funds.")
        return

    accounts[username]["balance"] -= amount
    accounts[username]["transactions"].append(
        f"Withdrawal: -${amount:.2f}"
    )

    print(f"Successfully withdrew ${amount:.2f}")


def view_transactions(username):
    transactions = accounts[username]["transactions"]

    print("\n===== TRANSACTION HISTORY =====")

    if not transactions:
        print("No transactions yet.")
        return

    for number, transaction in enumerate(transactions, 1):
        print(f"{number}. {transaction}")
    

    if not transactions:
        print("No transactions yet.")
        return

    for number, transaction in enumerate(transactions, 1):
        print(f"{number}. {transaction}")


def main(username):
    initialize_account(username)

    print("Welcome to SecureBank Version 3!")
    print(f"Logged in as: {username}")

    while True:
        print("\n===== SECUREBANK MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transaction History")
        print("5. Logout")

        choice = input("Choose an option: ")

        if choice == "1":
            check_balance(username)

        elif choice == "2":
            deposit(username)

        elif choice == "3":
            withdraw(username)

        elif choice == "4":
            view_transactions(username)

        elif choice == "5":
            print("Successfully logged out.")
            return

        else:
            print("Invalid option. Please try again.")

def authentication_menu():
    while True:
        print("\n===== SECUREBANK AUTHENTICATION =====")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            register()

        elif choice == "2":
            username = login()

            if username is not None:
                main(username)

        elif choice == "3":
            print("Thank you for using SecureBank!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    authentication_menu()
