from telegram.ext import  Application, CommandHandler
from api.methods import *

def setup_handlers(app: Application) -> None:
    """
    Sets up the command handlers for the Telegram bot.
    """
    start_handler = CommandHandler('start', start_callback)
    get_all_handler = CommandHandler('get_all', get_all_callback)
    get_current_handler = CommandHandler('get_current', get_current_callback)

    app.add_handler(start_handler)
    app.add_handler(get_all_handler)
    app.add_handler(get_current_handler)