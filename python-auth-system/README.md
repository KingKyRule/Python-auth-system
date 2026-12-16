# Python Authentication System

A command-line authentication system built with Python that supports user registration, login, password management, and persistent account storage.

## Features

- User registration and login
- Password hashing using PBKDF2-HMAC-SHA256
- Randomly generated password salts
- Password confirmation
- Duplicate username prevention
- Password changing
- Hidden password input
- JSON-based data storage
- Input validation and error handling
- Account management and logout

## Technologies Used

- Python 3
- JSON
- Hashlib
- Secrets
- Getpass
- Pathlib

## Project Structure

- `auth_system.py` — Main authentication program.
- `user.json` — Automatically generated local account storage; excluded from Git.
- `.gitignore` — Keeps local account data and Python cache files out of the repository.
- `README.md` — Project documentation.

## Installation

Make sure Python 3 is installed on your computer.

All required modules are included in Python's standard library. No additional packages are required.

## Running the Application

### Windows

```bash
python auth_system.py
```

### macOS / Linux

```bash
python3 auth_system.py
```

## Main Menu

```text
===== Authentication System =====
[1] Register
[2] Login
[3] Exit
```

## Account Menu

```text
Welcome back, username!
[1] View Account
[2] Change Password
[3] Logout
```

## Password Security

The authentication system uses the following security measures:

- PBKDF2-HMAC-SHA256 password hashing.
- 600,000 hashing iterations.
- Random 16-byte salts.
- Constant-time hash comparison using `secrets.compare_digest()`.
- Minimum password length of 8 characters.
- Password confirmation during registration and password changes.
- Current password verification before changing passwords.

Plaintext passwords are never saved to the JSON file.

## Data Storage

User account information is stored locally in `user.json`.

Each account contains a randomly generated salt and a password hash.

Example structure:

```json
{
    "username": {
        "salt": "generated_salt",
        "hash": "hashed_password"
    }
}
```

The JSON file is automatically created upon successful registration.

## Git Configuration

The included `.gitignore` excludes the local account database and Python cache files:

```gitignore
user.json
__pycache__/
*.py[cod]
```

Account data stays on your computer and is not included in the repository.

## Project Purpose

This project was developed to demonstrate backend development fundamentals, including:

- User authentication
- Password security
- File handling
- Data persistence
- Functions and modular programming
- Error handling
- Input validation
- Dictionary manipulation

This application is intended for educational purposes and local use.

## Author

**kingkyrule**

GitHub: [kingkyrule](https://github.com/kingkyrule)