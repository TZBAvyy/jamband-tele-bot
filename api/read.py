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

def get_bookings_by_tele_id(telegram_id: int, include_deleted: bool = False) -> list[Booking]:
    """Return all bookings made by the user by their telegram ID."""
    with Database() as database:
        query = "SELECT * FROM Bookings WHERE telegram_id = ?"
        if not include_deleted:
            query += " AND is_deleted = 0"
        rows = database.setup().execute(query, (telegram_id,)).fetchall()
    return [Booking.from_db_row(row) for row in rows]

def get_bookings_by_date(date: str) -> list[Booking]:
    """Return all bookings for a specific date."""
    with Database() as database:
        rows = database.setup().execute(
            "SELECT * FROM Bookings WHERE DATE(start_time) = ?", (date,)
        ).fetchall()
    return [Booking.from_db_row(row) for row in rows]

def get_all_tele_user() -> list[tuple[int, str]]:
    """Return all Telegram users as a list of tuples (telegram_id, name)."""
    with Database() as database:
        rows = database.setup().execute(
            "SELECT telegram_id, name FROM TeleUsers"
        ).fetchall()
    return [(row[0], row[1]) for row in rows]