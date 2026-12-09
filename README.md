# Cybersecurity Exploration 🔐

A beginner-friendly Python project exploring fundamental cybersecurity concepts through practical implementation.

## Projects

### 1. Password Hashing (`hashing.py`)
- Understanding SHA-256 hashing.
- Exploring how small input changes produce different hashes.
- Understanding the importance of password hashing.

### 2. Password Authentication (`password_auth.py`)
- User registration and login.
- Password hashing using PBKDF2-HMAC with SHA-256.
- Random salt generation.
- Storing user credentials in JSON.
- Supporting multiple users.
- Preventing duplicate usernames.
- Verifying passwords during login.

### 3. JSON Demonstration (`json_demo.py`)
- Writing Python data into JSON files.
- Reading JSON data using Python.
- Understanding `json.dump()` and `json.load()`.

## Technologies Used
- Python
- hashlib
- secrets
- JSON

## How to Run

1. Install Python.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Run the desired file:

```bash
python hashing.py
```

```bash
python password_auth.py
```

```bash
python json_demo.py
```

## Note
This is an educational project created to understand basic cybersecurity concepts. It is not intended for production authentication systems.

The `users.json` file is generated locally during registration and is intentionally excluded from this repository.

## Learning Outcome
Gained practical experience with cryptographic hashing, salting, password authentication, JSON file handling, and persistent data storage.
