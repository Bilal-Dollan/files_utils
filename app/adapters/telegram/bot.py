import os
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    filters,
)
from dotenv import load_dotenv

from app.adapters.telegram.handler import handle_document


def run_bot():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN not set")

    app = ApplicationBuilder().token(token).build()

    app.add_handler(
        MessageHandler(filters.Document.ALL, handle_document)
    )

    print("🤖 Telegram bot started")
    app.run_polling()
