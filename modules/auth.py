import bcrypt
import sqlite3

from database.auth_db import get_auth_database_connection


# ==========================================
# PASSWORD HASHING
# ==========================================

def hash_password(password):

    password_bytes = password.encode("utf-8")

    if len(password_bytes) > 72:
        raise ValueError("Password must not exceed 72 bytes.")

    hashed_password = bcrypt.hashpw(
        password_bytes,
        bcrypt.gensalt()
    )

    return hashed_password.decode("utf-8")


# ==========================================
# PASSWORD VERIFICATION
# ==========================================

def verify_password(password, password_hash):

    try:

        return bcrypt.checkpw(
            password.encode("utf-8"),
            password_hash.encode("utf-8")
        )

    except (ValueError, TypeError):

        return False


# ==========================================
# USER REGISTRATION
# ==========================================

def register_user(full_name, email, password):

    full_name = full_name.strip()
    email = email.strip().lower()

    if not full_name:
        return {
            "status": "error",
            "message": "Full name is required."
        }

    if not email:
        return {
            "status": "error",
            "message": "Email is required."
        }

    if len(password) < 8:
        return {
            "status": "error",
            "message": "Password must contain at least 8 characters."
        }

    if len(password.encode("utf-8")) > 72:
        return {
            "status": "error",
            "message": "Password must not exceed 72 bytes."
        }

    password_hash = hash_password(password)

    connection = get_auth_database_connection()

    try:

        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO users
            (full_name, email, password_hash)
            VALUES (?, ?, ?)
            """,
            (full_name, email, password_hash)
        )

        connection.commit()

        return {
            "status": "success",
            "message": "User registered successfully!"
        }

    except sqlite3.IntegrityError:

        return {
            "status": "error",
            "message": "Email already registered."
        }

    finally:

        connection.close()


# ==========================================
# USER LOGIN
# ==========================================

def authenticate_user(email, password):

    email = email.strip().lower()

    connection = get_auth_database_connection()

    try:

        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,)
        )

        user = cursor.fetchone()

        if user is None:

            return None

        if verify_password(password, user["password_hash"]):

            return {
                "id": user["id"],
                "full_name": user["full_name"],
                "email": user["email"]
            }

        return None

    finally:

        connection.close()