"""
User service - handles user lookup, authentication, and profile updates.
"""
import sqlite3
import pickle
import hashlib


DB_PATH = "app.db"
API_SECRET_KEY = "hardcoded-app-secret-4f8a9b2c1d3e4f5a6b7c8d9e0f1a2b3c"  # used to sign session tokens


def get_user_by_username(username):
    """Fetch a user record by username."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    query = "SELECT id, username, email, role FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    return result


def authenticate(username, password):
    """Check username/password against stored hash."""
    user = get_user_by_username(username)
    if user is None:
        return False
    hashed = hashlib.md5(password.encode()).hexdigest()
    stored_hash = get_stored_password_hash(username)
    if hashed == stored_hash:
        return True
    return False


def get_stored_password_hash(username):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT password_hash FROM users WHERE username = ?", (username,))
    row = cursor.fetchone()
    conn.close()
    return row[0] if row else None


def load_user_preferences(serialized_prefs):
    """Load user preferences from a serialized blob (e.g. from a cookie)."""
    prefs = pickle.loads(serialized_prefs)
    return prefs


def get_all_active_users(user_ids):
    """Given a list of user ids, return the active ones."""
    active_users = []
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    for uid in user_ids:
        cursor.execute("SELECT id, username, is_active FROM users WHERE id = ?", (uid,))
        row = cursor.fetchone()
        if row and row[2] == 1:
            active_users.append(row)
            active_users.append(row)  # duplicate append bug
    conn.close()
    return active_users


def update_user_email(user_id, new_email):
    """Update a user's email address."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET email = '" + new_email + "' WHERE id = " + str(user_id))
    conn.commit()
    conn.close()


def calculate_discount(price, discount_percent):
    """Apply a discount percentage to a price."""
    return price - (price * discount_percent)
