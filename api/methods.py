from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes

from api.bookings import read
from helper.functions import create_message_booking_list
from helper.constants import start_message, help_message, KEYBOARD_BUTTONS

async def start_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id=update.effective_chat.id, text=start_message)
    keyboard = ReplyKeyboardMarkup(KEYBOARD_BUTTONS, resize_keyboard=True)
    await context.bot.send_message(chat_id=update.effective_chat.id, text=help_message, reply_markup=keyboard)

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
