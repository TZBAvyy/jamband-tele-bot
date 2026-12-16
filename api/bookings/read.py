from telegram import Update
from telegram.ext import ContextTypes
from datetime import datetime

from helper.database import Database
from helper.sql_classes import Booking

async def read_all_entries(update: Update, context: ContextTypes.DEFAULT_TYPE):
	await context.bot.send_message(chat_id=update.effective_chat.id, text="Fetching all entries...")
	try:
		data = get_all_bookings()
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
	return [
		Booking(
			id=row["id"],
			band_id=row["band_id"],
			name_of_booker=row["name_of_booker"],
			start_time=(
				datetime.fromisoformat(row["start_time"])
				if isinstance(row["start_time"], str)
				else row["start_time"]
			),
			end_time=(
				datetime.fromisoformat(row["end_time"])
				if isinstance(row["end_time"], str)
				else row["end_time"]
			),
			is_deleted=bool(row["is_deleted"]),
		)
		for row in rows
	]