import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

password = input("Enter a password: ")
hashed = hash_password(password)
print("SHA-256 hash:", hashed)