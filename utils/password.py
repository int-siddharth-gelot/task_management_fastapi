import os 
import hashlib

def generate_salt() -> str:
    return os.urandom(16).hex()

def hash_password(password: str, salt: str) -> str:
    return hashlib.sha256((password+salt).encode()).hexdigest()

def verify_password(password: str, stored_password: str) -> bool:
    try:
        salt,hashed = stored_password.split("$")
    except ValueError:
        return False
    return hash_password(password,salt) == hashed