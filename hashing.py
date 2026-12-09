
import hashlib
import secrets

password = "hello"

# Generate a random salt
salt = secrets.token_hex(16)

# Combine password and salt
password_with_salt = password + salt

# Generate hash
hashed_password = hashlib.sha256(password_with_salt.encode()).hexdigest()

print("Original password:", password)
print("Generated salt:", salt)
print("Hashed password:", hashed_password)
