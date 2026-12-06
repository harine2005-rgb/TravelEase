import sqlite3
from datetime import date

from database.booking_db import get_booking_connection


# ==========================================
# CREATE BOOKING
# ==========================================

def create_booking(user_id, destination, checkin, checkout, guests):

    destination = destination.strip()

    if not destination:
        return {
            "status": "error",
            "message": "Destination is required."
        }

    if guests < 1:
        return {
            "status": "error",
            "message": "At least one guest is required."
        }

    try:
        checkin_date = date.fromisoformat(checkin)
        checkout_date = date.fromisoformat(checkout)

        if checkout_date <= checkin_date:
            return {
                "status": "error",
                "message": "Checkout must be after check-in."
            }

    except ValueError:
        return {
            "status": "error",
            "message": "Invalid booking dates."
        }

    connection = get_booking_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO bookings
            (user_id, destination, checkin, checkout, guests)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                user_id,
                destination,
                checkin,
                checkout,
                guests
            )
        )

        connection.commit()

        return {
            "status": "success",
            "message": "Booking created successfully!",
            "booking_id": cursor.lastrowid
        }

    except sqlite3.Error as error:

        return {
            "status": "error",
            "message": str(error)
        }

    finally:
        connection.close()


# ==========================================
# GET USER BOOKINGS
# ==========================================

def get_user_bookings(user_id):

    connection = get_booking_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT *
            FROM bookings
            WHERE user_id = ?
            ORDER BY created_at DESC
            """,
            (user_id,)
        )

        bookings = cursor.fetchall()

        return [dict(booking) for booking in bookings]

    finally:
        connection.close()


# ==========================================
# CANCEL BOOKING
# ==========================================

def cancel_booking(booking_id, user_id):

    connection = get_booking_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT id, status
            FROM bookings
            WHERE id = ? AND user_id = ?
            """,
            (booking_id, user_id)
        )

        booking = cursor.fetchone()

        if booking is None:
            return {
                "status": "error",
                "message": "Booking not found."
            }

        if booking["status"] == "Cancelled":
            return {
                "status": "error",
                "message": "This booking is already cancelled."
            }

        cursor.execute(
            """
            UPDATE bookings
            SET status = 'Cancelled'
            WHERE id = ? AND user_id = ?
            """,
            (booking_id, user_id)
        )

        connection.commit()

        return {
            "status": "success",
            "message": "Booking cancelled successfully!"
        }

    except sqlite3.Error:

        return {
            "status": "error",
            "message": "Unable to cancel booking."
        }

    finally:
        connection.close()