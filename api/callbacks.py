from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes, ConversationHandler

from datetime import datetime
from api import read
from api import create
from helper.functions import create_message_booking_list, check_booking
from helper.constants import MESSAGES, KEYBOARD_BUTTONS
from helper.sql_classes import Booking

async def start_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id=update.effective_chat.id, text=MESSAGES["start_message"])
    keyboard = ReplyKeyboardMarkup(KEYBOARD_BUTTONS, resize_keyboard=True, input_field_placeholder="Choose an option")
    await context.bot.send_message(chat_id=update.effective_chat.id, text=MESSAGES["help_message"], reply_markup=keyboard)

async def get_all_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        data = read.get_all_bookings()
        chat_response = create_message_booking_list(data)
    except Exception as e:
        chat_response = f"An error occurred, {e}"
    await context.bot.send_message(chat_id=update.effective_chat.id, text=chat_response)

async def get_current_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        data = read.get_current_bookings()
        chat_response = create_message_booking_list(data)
    except Exception as e:
        chat_response = f"An error occurred, {e}"
    await context.bot.send_message(chat_id=update.effective_chat.id, text=chat_response)

async def cancel_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Cancels any conversation."""
    await update.message.reply_text(text=MESSAGES["cancel"])
    return ConversationHandler.END

async def add_booking_start_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Start of booking conversation. Asks the user for their name."""
    await update.message.reply_text(text=MESSAGES["add_booking_start"])

    user = update.effective_user
    create.add_tele_user(user.id, user.first_name)
    context.user_data['user_id'] = user.id

    return 1

async def add_booking_name_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handles the user's name input and asks for the booking date."""
    booking_name = update.message.text
    context.user_data['booking_name'] = booking_name

    await update.message.reply_text(text=MESSAGES["add_booking_date"])

    return 2

async def add_booking_date_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handles the user's date input and asks for the booking time."""
    booking_date = update.message.text
    context.user_data['date'] = booking_date

    existing_bookings = read.get_bookings_by_date(datetime.fromisoformat(booking_date))
    exist_book_response = create_message_booking_list(existing_bookings)

    context.user_data['existing_bookings'] = existing_bookings
    await update.message.reply_text(text=f"Existing bookings for {booking_date}:\n{exist_book_response}")

    await update.message.reply_text(text=MESSAGES["add_booking_time"])

    return 3

async def add_booking_time_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handles the user's time input and finalizes the booking."""
    booking_times = update.message.text
    start_time, end_time = booking_times.split('-')
    start_dt = datetime.strptime(context.user_data['date'] + ' ' + start_time, "%Y-%m-%d %H%M")
    end_dt = datetime.strptime(context.user_data['date'] + ' ' + end_time, "%Y-%m-%d %H%M")
    
    new_booking = Booking(
        id=None,
        name_of_user=context.user_data['booking_name'],
        start_time=start_dt,
        end_time=end_dt,
        is_deleted=False,
        telegram_id=context.user_data['user_id'],
    )

    for existing_booking in context.user_data['existing_bookings']:
        if check_booking(new_booking, existing_booking):
            await update.message.reply_text(text=MESSAGES["booking_overlap"])
            return ConversationHandler.END
        
    try:
        create.add_booking(new_booking)
    except Exception as e:
        await update.message.reply_text(text=MESSAGES["booking_error"].format(error=e))
        return ConversationHandler.END
        
    await update.message.reply_text(text=MESSAGES["booking_success"].format(name=new_booking.name_of_user, start_time=start_time, end_time=end_time, date=context.user_data['date']))

    return ConversationHandler.END

async def get_all_tele_users_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Fetches all Telegram users and sends them as a message."""
    try:
        users = read.get_all_tele_user()
        user_list = "\n".join([f"ID: {user[0]}, Name: {user[1]}" for user in users])
        chat_response = f"All Telegram Users:\n{user_list}"
    except Exception as e:
        chat_response = f"An error occurred while fetching users: {e}"
    
    await context.bot.send_message(chat_id=update.effective_chat.id, text=chat_response)

async def get_users_bookings_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Fetches all bookings for the user and sends them as a message."""
    user_id = update.effective_user.id
    try:
        bookings = read.get_bookings_by_tele_id(telegram_id=user_id)
        if bookings:
            booking_list = "\n".join([f"Booking ID: {booking.id}, Name: {booking.name_of_user}, Start: {booking.start_time}, End: {booking.end_time}" for booking in bookings])
            chat_response = f"Your Bookings:\n{booking_list}"
        else:
            chat_response = "You have no bookings."
    except Exception as e:
        chat_response = f"An error occurred while fetching your bookings: {e}"
    
    await context.bot.send_message(chat_id=update.effective_chat.id, text=chat_response)