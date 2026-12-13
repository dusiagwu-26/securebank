# SecureBank

## Project Overview

SecureBank is a Python-based command-line banking application designed to demonstrate software engineering, financial transaction processing, and secure coding principles.

## Current Features — Version 3

- Account balance inquiries
- Deposits and withdrawals
- Transaction history
- Financial input validation
- Exception handling
- Prevention of invalid transaction amounts
- Accurate monetary calculations using Python's Decimal module

## Technologies Used

- Python
- Git and GitHub
- Visual Studio Code
- Python Decimal module

## How to Run

Clone the repository:

`git clone https://github.com/dusiagwu-26/securebank.git`

Navigate to the project directory:

`cd securebank`

Run the application:

`python3 main.py`

## Version 3 – Authentication and Account Security

- User registration and login
- Password hashing using bcrypt
- Password masking using getpass
- Login attempt limits
- Individual user account balances
- Individual transaction histories
- Logout functionality
- Financial input validation
- Insufficient funds protection

## Installation and Usage

Clone the repository:

```bash
git clone https://github.com/dusiagwu-26/securebank.git
cd securebank
```

Create and activate a virtual environment (macOS/Linux):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## Current Limitations

User credentials, account balances, and transaction histories are stored in memory and reset when the application closes. Persistent database storage will be introduced in Version 4.

## Development Roadmap

- Version 3: User authentication and password hashing
- Version 4: SQLite database integration
- Version 5: Multiple accounts and money transfers
- Version 6: Automated testing and security analysis
- Version 7: REST API and web interface
- Version 8: C++ implementation

## Disclaimer

This project is an educational banking simulation and is not intended for real financial transactions.

## Author

Denzel Usiagwu

Cybersecurity Systems | Software Engineering | Application Security