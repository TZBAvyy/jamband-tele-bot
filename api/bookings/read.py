from datetime import datetime, timezone
from helper.database import Database
from helper.sql_classes import Booking

def get_all_bookings(include_deleted: bool = False) -> list[Booking]:
    """Return all bookings, converting database rows to Booking objects."""
    with Database() as database:
        query = "SELECT * FROM Bookings"
        if not include_deleted:
            query += " WHERE is_deleted = 0"
        query += " ORDER BY start_time, id"
        rows = database.setup().execute(query).fetchall()
    return [Booking.from_db_row(row) for row in rows]

def get_current_bookings() -> list[Booking]:
    """Return all bookings, converting database rows to Booking objects."""
    current_date = datetime.now(timezone.utc)
    with Database() as database:
        rows = database.setup().execute(
            "SELECT * FROM Bookings WHERE start_time > ? ORDER BY start_time, id", (current_date,)
        ).fetchall()
    return [Booking.from_db_row(row) for row in rows]

def get_booking(booking_id: int = None, name: str = None, band_id: int = None) -> Booking | None:
    """Return a single booking by its ID, name, or band ID, or None if not found."""
    with Database() as database:
        if booking_id is not None:
            row = database.setup().execute(
                "SELECT * FROM Bookings WHERE id = ?", (booking_id,)
            ).fetchone()
        elif name is not None:
            row = database.setup().execute(
                "SELECT * FROM Bookings WHERE name_of_booker = ?", (name,)
            ).fetchone()
        elif band_id is not None:
            row = database.setup().execute(
                "SELECT * FROM Bookings WHERE band_id = ?", (band_id,)
            ).fetchone()
        else:
            return None
    if row is None:
        return None
    return Booking.from_db_row(row)

def get_bookings_by_date(date: str) -> list[Booking]:
    """Return all bookings for a specific date."""
    with Database() as database:
        rows = database.setup().execute(
            "SELECT * FROM Bookings WHERE DATE(start_time) = ?", (date,)
        ).fetchall()
    return [Booking.from_db_row(row) for row in rows]