import logging
from pathlib import Path
from telegram.ext import ApplicationBuilder
import os
from dotenv import load_dotenv

from api.handlers import setup_handlers
from api.methods import *
from helper.database import Database

def main():
    load_dotenv()
    TELE_API_TOKEN = os.getenv("TELE_API_TOKEN", "")
    ENV = os.getenv("ENV", "prod")
    os.environ.pop("SSL_CERT_FILE", None)

    logging.basicConfig(
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        level=logging.INFO
    )

    application = ApplicationBuilder().token(TELE_API_TOKEN).build()
    
    init_db(env=ENV)
    setup_handlers(application)
    
    application.run_polling()

def init_db(env: str):
    with Database() as db:
        conn = db.setup()
        if env == "dev":
            conn.executescript(Path("init_dev.sql").read_text(encoding='utf-8'))
            conn.executescript(Path("test.sql").read_text(encoding='utf-8'))
        elif env == "prod":
            conn.executescript(Path("init.sql").read_text(encoding='utf-8'))

if __name__ == '__main__':
    main()