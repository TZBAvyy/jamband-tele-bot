from telegram import Update
from telegram.ext import ContextTypes
from datetime import datetime

from helper.database import Database
from helper.sql_classes import Booking
from helper.functions import create_booking_obj

async def read_all_entries(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        data = get_all_bookings()
        if len(data) == 0:
            chat_response = "No bookings found."
        else:
            chat_response = "All Bookings:\n-------------------------\n"
        for booking in data:
            start_time_str = booking.start_time.strftime("%Y-%m-%d %H:%M:%S")
            end_time_str = booking.end_time.strftime("%Y-%m-%d %H:%M:%S")
            chat_response += (
            f"Booking ID: {booking.id}\n"
            f"Name of Booker: {booking.name_of_booker}\n"
            f"Start Time: {start_time_str}\n"
            f"End Time: {end_time_str}\n"
            "-------------------------\n"
            )
    except Exception:
        chat_response = "An error occurred"
    await context.bot.send_message(chat_id=update.effective_chat.id, text=chat_response)

def get_all_bookings(include_deleted: bool = False) -> list[Booking]:
    """Return all bookings, converting database rows to Booking objects."""
    with Database() as database:
        query = "SELECT * FROM Bookings"
        if not include_deleted:
            query += " WHERE is_deleted = 0"
        query += " ORDER BY start_time, id"
        rows = database.setup().execute(query).fetchall()
    return [create_booking_obj(row) for row in rows]

def get_booking_by_id(booking_id: int) -> Booking | None:
    """Return a single booking by its ID, or None if not found."""
    with Database() as database:
        row = database.setup().execute(
            "SELECT * FROM Bookings WHERE id = ?", (booking_id,)
        ).fetchone()
    if row is None:
        return None
    return create_booking_obj(row)