# Python Authentication System

This small Python script simulates the account checks behind a login page in the terminal. It also demonstrates how to use JSON files and built-in Python modules to locate, store, update, and retrieve user account information.

The system allows users to register an account, log in, change their password, and log out directly through the terminal.

## Features

- Account registration and login
- Password hashing and salting
- Password verification
- Password changing
- JSON file storage
- Input validation
- Error handling
- Account management

## Imports

- `json` — Stores and retrieves user account information.
- `hashlib` — Hashes passwords using PBKDF2-HMAC-SHA256.
- `secrets` — Generates random password salts and compares password hashes.
- `getpass` — Hides passwords when typing in the terminal.
- `pathlib` — Locates and accesses files within the project folder.

## Project Structure

```text
python-auth-system/
├── auth_system.py
├── user.json
├── .gitignore
└── README.md
```

The `user.json` file is automatically created when a user registers an account.

## How to Run

Make sure Python is installed, open the project folder in your terminal, and run:

```bash
python auth_system.py
```

No additional libraries are required.

## Try the login flow

1. Choose **1** to register a test username and confirm a password of at least eight characters. The script rejects empty or duplicate usernames.
2. Exit and restart the program. Choose **2** to log in. Try an incorrect password first, then the correct one.
3. After signing in, choose **1** to view your username, **2** to change your password, or **3** to log out.

## How the script checks a password

Registration saves the username, a random salt, and a password hash in `user.json`. The password itself stays out of the file.

At login, the script looks up the username. If the account exists, it uses the saved salt and 600,000 iterations of PBKDF2-HMAC-SHA256 to hash the entered password. A matching hash opens the account menu. An unknown username or a mismatched hash results in a failed login.

Keep `user.json` local and use test credentials.

## Project Purpose

I built this project to practice backend development and improve my understanding of authentication, password hashing, file handling, data storage, and how different Python functions work together.

This project is intended for learning and local use.


## Author

[kingkyrule](https://github.com/KingKyRule)
