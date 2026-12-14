# Riverbank ATM System 🏦

Riverbank ATM is a Python-based ATM simulation that demonstrates basic banking operations through both a command-line interface (CLI) and a graphical user interface (GUI).

The project simulates common ATM operations, including cash withdrawals, deposits, balance inquiries, and transaction PIN management.

It was developed to practise Python programming, conditional logic, functions, input validation, and graphical application development using Tkinter.

## Features

### Command-Line Version
- Cash withdrawal
- Cash deposit
- Account balance inquiry
- Transaction PIN verification
- Transaction PIN change
- Menu-driven interaction
- Transaction success and error messages

### Graphical Version
- Dedicated login screen
- Masked PIN input
- ATM dashboard
- Live account balance display
- Cash withdrawal with PIN authentication
- Cash deposit with PIN authentication
- Balance inquiry
- Transaction PIN change
- Exit confirmation dialog
- Custom graphical interface

## Default Account Details

| Account Detail | Default Value |
|---|---|
| Initial Balance | 250,000 |
| Default PIN | 1234 |

**Note:** The default PIN is intended for testing and demonstration purposes.

## Technologies Used

- **Python 3** – Core programming language
- **Tkinter** – Graphical user interface
- **Messagebox** – Transaction notifications and confirmation dialogs
- **Simpledialog** – User input dialogs

All features use Python's standard library; no external packages are required.

## Project Structure

```text
riverbank-atm-machine/
│
├── atm.py
├── atm_gui.py
└── README.md
```

| File | Description |
|---|---|
| `atm.py` | Command-line ATM simulation |
| `atm_gui.py` | Graphical ATM application built with Tkinter |
| `README.md` | Project documentation |

## Getting Started

### Prerequisites

- Python 3 installed on your computer.
- Tkinter available for running the graphical version.

### Installation

1. Clone the repository:

```bash
git clone https://github.com/theauracle-x/riverbank-atm-machine.git
```

2. Navigate into the project directory:

```bash
cd riverbank-atm-machine
```

## Running the Application

### Command-Line Version

```bash
python atm.py
```

### Graphical Version

```bash
python atm_gui.py
```

## How It Works

The command-line version displays a menu of available banking operations. Users select an action and provide the required information, including their transaction PIN where applicable.

The graphical version starts with a login screen. After successful authentication, users gain access to an ATM dashboard where they can perform transactions and manage their PIN.

The account balance is updated after successful deposits and withdrawals.

## Security and Limitations

Riverbank ATM is an educational simulation and is not designed for real financial transactions.

- Account information is stored in program variables.
- Account balances are not saved permanently.
- The default PIN is hardcoded in the source code.
- There is no database integration or real banking infrastructure.
- The application does not implement production-grade authentication or security controls.

Changes to the account balance and PIN are temporary and reset when the application is restarted.

## Learning Objectives

This project provided practical experience with:

- Python variables and data types
- Conditional statements
- While loops
- Functions and global variables
- User input validation
- Exception handling
- Authentication logic
- Financial transaction logic
- GUI development using Tkinter

## Future Improvements

Potential improvements include:

- Database integration for persistent account records
- Multiple user accounts
- Improved authentication and security
- Transaction history
- More comprehensive input validation
- Improved account management features

## Author

**Seraphim**

- GitHub: [@theauracle-x](https://github.com/theauracle-x)
- Email: theauracle.x@gmail.com

---

*This project is part of my ongoing journey in Python programming and software development.*
