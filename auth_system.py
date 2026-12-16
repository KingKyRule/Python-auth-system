import json
import hashlib
import secrets

from getpass import getpass
from pathlib import Path

database = Path(__file__).resolve().with_name("user.json")

def load_user():
    if not database.exists():
        return{}

    with database.open("r", encoding="utf-8") as file:
        return json.load(file)

def save_users(users):
    with database.open("w", encoding="utf-8") as file:
        json.dump(users, file, indent=4)

def hash_password(password, salt):
    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        600_000
    )

    return hashed.hex()

def register():
    users = load_user()
    
    username = input("Username: ").strip().lower()

    if not username:
        print("Username cannot be empty.")
        return

    if username in users:
        print ("Username already exists.")
        return

    password = getpass("Password: ")

    if len(password) < 8:
        print("Password must contain at least 8 characters.")
        return

    confirm = getpass("Confirm password: ")

    if password != confirm:
        print("Passwords do not match.")
        return

    salt = secrets.token_hex(16)

    users[username] = {
        "salt": salt,
        "hash": hash_password(password, salt)
    }

    save_users(users)

    print("Account created seccessfully!")

def login():
    users = load_user()

    username = input("Username: ").strip().lower()
    password = getpass("PAssword: ")

    if username not in users:
        print("Invalid username or password.")
        return
    account = users[username]

    salt = account["salt"]
    stored_hash = account["hash"]

    entered_hash = hash_password(password, salt)

    if secrets.compare_digest(entered_hash, stored_hash):
        print("Login successful!")
        account_menu(username)
    else:
        print("Invalid usernmae or password.")
    
def change_password(username):
    users = load_user()

    account = users[username]

    salt = account["salt"]
    stored_hash = account["hash"]

    current_password = getpass("Current password: ")

    entered_hash = hash_password(current_password, salt)

    if not secrets.compare_digest(entered_hash, stored_hash):
        print("Incorrect password.")
        return

    new_password = getpass("New password: ")

    if len(new_password) < 8:
        print("Password must contain at least 8 characters.")
        return

    if new_password == current_password:
        print("New password must be different")
        return

    confirm_password = getpass("confirm new password: ")

    if new_password != confirm_password:
        print("Password do not match.")
        return

    new_salt = secrets.token_hex(16)

    new_hash = hash_password(new_password, new_salt)

    account["salt"] = new_salt
    account["hash"] = new_hash

    save_users(users)

    print("Password change succssfully!")
  
def account_menu(username):
    while True:
        print(f"\nWelcome back, {username}!")
        print("[1] View Account")
        print("[2] Change Password")
        print("[3] Logout")

        choice = input("Select an option: ")

        if choice == "1":
            print(f"Username: {username}")

        elif choice == "2":
            change_password(username)

        elif choice == "3":
            print("Logged out successfully.")
            break

        else:
            print("Invalid option.")

def main():
    while True:
        print("\n===== Authentication System =====")
        print("[1] Register")
        print("[2] Login")
        print("[3] Exit")

        choice = input("Select an option: ")

        try:
            if choice == "1":
                register()

            elif choice == "2":
                login()

            elif choice == "3":
                print("Goodbye!")
                break

            else:
                print("Invalid option.")

        except json.JSONDecodeError:
            print("Database contains invalid JSON.")

        except OSError:
            print("Unable to access the database.")


if __name__ == "__main__":
    main()

