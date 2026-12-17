from telegram import Update
from telegram.ext import ContextTypes
from helper.database import Database
from helper.sql_classes import Booking

def add_booking(booking: Booking) -> None:
    """Insert a booking and return it with its database-assigned ID."""
    with Database() as database:
        database.setup().execute(
            """INSERT INTO Bookings
                (band_id, name_of_user, telegram_id, start_time, end_time, is_deleted)
                VALUES (?, ?, ?, ?, ?, ?)""",
            (
                booking.band_id,
                booking.name_of_user,
                booking.telegram_id,
                booking.start_time,
                booking.end_time,
                False,
            ),
        )

def add_tele_user(telegram_id: int, name: str) -> None:
    """Insert a new Telegram user into the TeleUsers table."""
    with Database() as database:
        database.setup().execute(
            "INSERT INTO TeleUsers (telegram_id, name) VALUES (?, ?) ON CONFLICT(telegram_id) DO NOTHING",
            (telegram_id, name),
        )