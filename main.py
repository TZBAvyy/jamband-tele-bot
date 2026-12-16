import logging
from pathlib import Path
from telegram import Update
from telegram.ext import filters, MessageHandler, ApplicationBuilder, ContextTypes, CommandHandler
import os
from dotenv import load_dotenv

from api.bookings import read
from messages import start_message, help_message
from helper.database import Database

load_dotenv()
TELE_API_TOKEN = os.getenv("TELE_API_TOKEN", "")
ENV = os.getenv("ENV", "prod")
os.environ.pop("SSL_CERT_FILE", None)

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id=update.effective_chat.id, text=start_message)
    await help_command(update, context)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id=update.effective_chat.id, text=help_message)

def init_db(env: str):
    with Database() as db:
        conn = db.setup()
        if env == "dev":
            conn.executescript(Path("init_dev.sql").read_text(encoding='utf-8'))
            conn.executescript(Path("test.sql").read_text(encoding='utf-8'))
        elif env == "prod":
            conn.executescript(Path("init.sql").read_text(encoding='utf-8'))

if __name__ == '__main__':
    application = ApplicationBuilder().token(TELE_API_TOKEN).build()
    init_db(env=ENV)
    
    start_handler = CommandHandler('start', start)
    help_handler = CommandHandler('help', help_command)
    read_handler = CommandHandler('read', read.read_all_entries)

    application.add_handler(start_handler)
    application.add_handler(help_handler)
    application.add_handler(read_handler)
    
    application.run_polling()