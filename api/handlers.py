from telegram.ext import  Application, CommandHandler, ConversationHandler, MessageHandler, filters
from api.callbacks import *

def setup_handlers(app: Application) -> None:
    """
    Sets up the command handlers for the Telegram bot.
    """
    start_handler = CommandHandler('start', start_callback)
    get_all_handler = CommandHandler('get_all', get_all_callback)
    get_current_handler = CommandHandler('get_current', get_current_callback)
    get_tele_users_handler = CommandHandler('get_tele_users', get_all_tele_users_callback)
    get_my_bookings_handler = CommandHandler('get_my_bookings', get_users_bookings_callback)

    add_booking_handler = ConversationHandler(
    entry_points=[CommandHandler("add_booking", add_booking_start_callback)],
    states={
        NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, add_booking_name_callback)],
        DATE: [MessageHandler(filters.TEXT & ~filters.COMMAND, add_booking_date_callback)],
        TIME: [MessageHandler(filters.TEXT & ~filters.COMMAND, add_booking_time_callback)],
    },
    fallbacks=[CommandHandler("cancel", cancel_callback)],
    )

    app.add_handler(start_handler)
    app.add_handler(get_all_handler)
    app.add_handler(get_current_handler)
    app.add_handler(get_tele_users_handler)
    app.add_handler(get_my_bookings_handler)
    app.add_handler(add_booking_handler)