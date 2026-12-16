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

