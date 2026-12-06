import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATABASE_PATH = BASE_DIR / "travel_booking.db"


def get_booking_connection():

    connection = sqlite3.connect(DATABASE_PATH)

    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def create_bookings_table():

    connection = get_booking_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookings (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER NOT NULL,

            destination TEXT NOT NULL,

            checkin DATE NOT NULL,

            checkout DATE NOT NULL,

            guests INTEGER NOT NULL,

            status TEXT DEFAULT 'Confirmed',

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (user_id)
                REFERENCES users(id)
        )
    """)

    connection.commit()

    connection.close()

    print("Bookings table created successfully!")


if __name__ == "__main__":

    create_bookings_table()