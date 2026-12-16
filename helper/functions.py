from typing import Any
from .sql_classes import Booking, Event

def check_booking(existing: Booking | Event, new: Booking) -> bool:
    """Return whether a new booking conflicts with an existing booking or event."""
    if existing.is_deleted:
        return False

    if (
        existing.start_time is None
        or existing.end_time is None
        or new.start_time is None
        or new.end_time is None
    ):
        return False

    # Treat intervals as [start, end), so a booking starting exactly when
    # another ends does not conflict.
    return existing.start_time < new.end_time and new.start_time < existing.end_time

def create_message_booking_list(data: list[Booking]) -> str:
    if len(data) == 0:
        chat_response = "No bookings found."
    else:
        chat_response = "All Bookings:\n-------------------------\n"
    for booking in data:
        chat_response += (
        f"Booking ID: {booking.id}\n"
        f"Name of Booker: {booking.name_of_booker}\n"
        f"Start Time: {booking.start_time}\n"
        f"End Time: {booking.end_time}\n"
        f"Is Deleted: {booking.is_deleted}\n"
        "-------------------------\n"
        )
    return chat_response