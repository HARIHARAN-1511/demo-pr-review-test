"""
User service - handles user lookup, authentication, and profile updates.
"""
import sqlite3
import hashlib


DB_PATH = "app.db"


def get_user_by_username(username):
    """Fetch a user record by username."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, username, email, role FROM users WHERE username = ?",
        (username,)
    )
    result = cursor.fetchone()
    conn.close()
    return result


def authenticate(username, password):
    """Check username/password against stored hash."""
    user = get_user_by_username(username)
    if user is None:
        return False
    hashed = hashlib.sha256(password.encode()).hexdigest()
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
    conn.close()
    return active_users


def update_user_email(user_id, new_email):
    """Update a user's email address."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET email = ? WHERE id = ?", (new_email, user_id))
    conn.commit()
    conn.close()


def calculate_discount(price, discount_percent):
    """Apply a discount percentage to a price. discount_percent is 0-100."""
    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")
    return price - (price * discount_percent / 100)
