from telegram import KeyboardButton

COMMANDS: dict[str, str] = {
    "start": "Start the bot and display the welcome message.",
    "get_all": "Get all bookings.",
    "get_current": "Get current bookings.",
    "get_tele_users": "Get all Telegram users.",
    "add_booking": "Add a new booking.",
    "get_my_bookings": "Get your bookings.",
}

KEYBOARD_BUTTONS: list[list[KeyboardButton]] = [
    [KeyboardButton(f"/{command}") for command in COMMANDS.keys()]
]

MESSAGES: dict[str, str] = {
    "start_message": "Hi, I'm Hall 1 Jamband's Music Room Booking Bot!",

    "help_message": "Here are the list of commands available:\n" + "\n".join([f"/{command} - {description}" for command, description in COMMANDS.items()]),

    "add_booking_start": "Please provide the following details for the booking.\n1. Could I get the name for the booking? (Either you or the person you are booking for)",

    "add_booking_date": "2. What date would you like to book? (Please use YYYY-MM-DD format)",

    "add_booking_time": "3. What time to what time would you like to book? (Please use 24 hour HHMM format, e.g., 1400-1500)",

    "booking_success": "Booking successful! Thank you for your submission.\n{booking_display_singular}",

    "booking_overlap": "The requested booking time overlaps with an existing booking. Please try again with a different time.",

    "error": "An error occurred: {error}",

    "booking_not_found": "No bookings found for the specified criteria.",

    "booking_display_singular": "\nName: {name_of_user}\nStart Time: {start_time}\nEnd Time: {end_time}\n",

    "booking_display_multiple": "-- {date} --{bookings_per_date}--------------------------\n",
    
    "cancel": "Process cancelled. If you wish to start over, please use the command again.",
}