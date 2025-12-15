import json
import os
import hashlib

DB_FILE = "user_db.json"

def init_db():
    """Creates the database file if it doesn't exist."""
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, "w") as f:
            # Create a default admin account: admin / admin
            default_db = {"admin": hash_password("admin")}
            json.dump(default_db, f)

def hash_password(password):
    """Encrypts password so we don't store it in plain text."""
    return hashlib.sha256(str.encode(password)).hexdigest()

def verify_login(username, password):
    """Checks if username exists and password matches."""
    init_db()
    with open(DB_FILE, "r") as f:
        users = json.load(f)
    
    if username in users:
        # Check if the hash matches
        if users[username] == hash_password(password):
            return True
    return False

def create_user(username, password):
    """Saves a new user to the database."""
    init_db()
    with open(DB_FILE, "r") as f:
        users = json.load(f)
    
    if username in users:
        return False, "User already exists!"
    
    users[username] = hash_password(password)
    
    with open(DB_FILE, "w") as f:
        json.dump(users, f)
        
    return True, "Account created! Please log in."