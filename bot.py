import logging
import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from google import genai

# Завантажуємо .env
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not BOT_TOKEN:
    raise ValueError("❌ BOT_TOKEN не знайдено у .env")

if not GEMINI_API_KEY:
    raise ValueError("❌ GEMINI_API_KEY не знайдено у .env")

logging.basicConfig(level=logging.INFO)

client = genai.Client(api_key=GEMINI_API_KEY)

MODEL_NAME = "gemini-2.5-flash-lite"

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=user_text
        )

        reply_text = response.text or "Відповідь порожня 🤔"

    except Exception as e:
        logging.error(f"Gemini error: {e}")
        reply_text = "Сталася помилка при зверненні до Gemini 😔"

    await update.message.reply_text(reply_text)


if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Бот з Gemini запущений…")
    app.run_polling()
