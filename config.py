import os
from dotenv import load_dotenv

# Завантажуємо змінні з файлу .env
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError(
        "Не знайдено BOT_TOKEN. Створи файл .env і додай туди токен бота."
    )
