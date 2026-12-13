
from decimal import Decimal, InvalidOperation
from auth import register, login

# SecureBank Version 3
balance = Decimal("1000.00")
transactions = []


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


def check_balance():
    print(f"\nCurrent balance: ${balance:.2f}")


def deposit():
    global balance

    amount = get_amount()
    if amount is None:
        return

    balance += amount
    transactions.append(f"Deposit: +${amount:.2f}")
    print("Deposit successful!")


def withdraw():
    global balance

    amount = get_amount()
    if amount is None:
        return

    if amount > balance:
        print("Transaction denied: Insufficient funds.")
        return

    balance -= amount
    transactions.append(f"Withdrawal: -${amount:.2f}")
    print("Withdrawal successful!")


def view_transactions():
    print("\n--- Transaction History ---")

    if not transactions:
        print("No transactions yet.")
        return

    for number, transaction in enumerate(transactions, 1):
        print(f"{number}. {transaction}")


def main():
    print("Welcome to SecureBank Version 3!")

    while True:
        print("\n===== SECUREBANK MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transaction History")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            view_transactions()
        elif choice == "5":
            print("Thank you for using SecureBank!")
            break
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
                main()
                break

        elif choice == "3":
            print("Thank you for using SecureBank!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    authentication_menu()
