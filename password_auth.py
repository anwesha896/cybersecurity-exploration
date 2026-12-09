import hashlib
import secrets
import json
import os

print("1. Register")
print("2. Login")

choice = input("Choose an option: ")

if os.path.exists("users.json"):
    with open("users.json", "r") as file:
        users = json.load(file)
else:
    users = {}

if choice == "1":

    username = input("Create username: ")
    password = input("Create password: ")

    if username in users:
        print("Username already exists!")

    else:
        salt = secrets.token_bytes(16)

        hashed_password = hashlib.pbkdf2_hmac("sha256",password.encode(),salt,100000)

        users[username] = {
            "salt": salt.hex(),
            "password_hash": hashed_password.hex()
        }

        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)

        print("Registration successful!")

elif choice == "2":

    username = input("Enter username: ")

    if username not in users:
        print("User not found!")

    else:
        print("User found!")
        password = input("Enter password: ")
        # Retrieve original salt
        salt = bytes.fromhex(users[username]["salt"])
        # Generate hash using entered password
        login_hash = hashlib.pbkdf2_hmac("sha256",password.encode(),salt,100000)
        # Compare hashes
        if login_hash.hex() == users[username]["password_hash"]:
            print("Login successful!")
        else:
            print("Incorrect password!")

else:
    print("Invalid choice!")
