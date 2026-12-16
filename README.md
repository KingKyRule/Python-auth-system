# Python Authentication System

This project shows how login systems, user authentication, and password hashing work in Python. It also demonstrates how to use JSON files and built-in Python modules to locate, store, update, and retrieve user account information.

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

## Project Purpose

I built this project to practice backend development and improve my understanding of authentication, password hashing, file handling, data storage, and how different Python functions work together.

This project is intended for learning and local use.
