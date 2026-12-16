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

def create_booking_obj(item: Any) -> Booking:
    """Convert a database row or dictionary to a Booking object."""
    return Booking(
        id=item["id"],
        band_id=item["band_id"],
        name_of_booker=item["name_of_booker"],
        start_time=item["start_time"],
        end_time=item["end_time"],
        is_deleted=bool(item["is_deleted"]),
    )
