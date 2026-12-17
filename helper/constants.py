from telegram import KeyboardButton

COMMANDS: dict[str, str] = {
    "start": "Start the bot and display the welcome message.",
    "get_all": "Get all bookings.",
    "get_current": "Get current bookings.",
    "get_tele_users": "Get all Telegram users.",
    "add_booking": "Add a new booking.",
    "get_my_bookings": "Get your bookings.",
}

start_message: str = """
Hi, I'm Hall 1 Jamband's Music Room Booking Bot!
"""

help_message: str = "Here are the list of commands available:\n" + "\n".join([f"/{command} - {description}" for command, description in COMMANDS.items()])

KEYBOARD_BUTTONS: list[list[KeyboardButton]] = [
    [KeyboardButton(f"/{command}") for command in COMMANDS.keys()]
]