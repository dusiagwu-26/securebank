import bcrypt
from getpass import getpass

users = {}


def register():
    print("\n===== CREATE ACCOUNT =====")

    username = input("Create username: ").strip().lower()

    if not username:
        print("Username cannot be empty.")
        return

    if username in users:
        print("Username already exists.")
        return

    password = getpass("Create password: ")

    if len(password) < 12:
        print("Password must be at least 12 characters.")
        return

    if len(password.encode("utf-8")) > 72:
        print("Password is too long.")
        return

    confirm = getpass("Confirm password: ")

    if password != confirm:
        print("Passwords do not match.")
        return

    users[username] = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    print("Account created successfully!")


def login():
    print("\n===== SECURE LOGIN =====")

    for attempt in range(3):
        username = input("Username: ").strip().lower()
        password = getpass("Password: ")
        password_bytes = password.encode("utf-8")

        if (
            username in users
            and len(password_bytes) <= 72
            and bcrypt.checkpw(password_bytes, users[username])
        ):
            print(f"Welcome, {username}!")
            return username

        print("Invalid username or password.")
        print(f"Attempts remaining: {2 - attempt}")

    print("Login attempt limit reached.")
    return None