from datetime import datetime
from typing import Any

from helper.constants import MESSAGES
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
        return MESSAGES["booking_not_found"]

    date_to_booking_message: dict[str, str] = {}
    for booking in data:
        date = booking.start_time.strftime("%Y-%m-%d")
        booking_message = MESSAGES["booking_display_singular"].format(
            name_of_user=booking.name_of_user,
            start_time=booking.start_time.strftime("%H:%M"),
            end_time=booking.end_time.strftime("%H:%M"),
        )
        if date not in date_to_booking_message:
            date_to_booking_message[date] = ""
        date_to_booking_message[date] += booking_message

    date_to_booking_message = dict(sorted(date_to_booking_message.items()))
    chat_response = ""
    for date, bookings in date_to_booking_message.items():
        chat_response += MESSAGES["booking_display_multiple"].format(
            date=date,
            bookings_per_date=bookings
        )

    return chat_response