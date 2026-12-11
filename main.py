"""Лабораторна робота №7: Telegram echo-бот."""

import os

import telebot
from dotenv import load_dotenv


def main():
    """Точка входу в програму."""
    load_dotenv()

    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError(
            "Не знайдено BOT_TOKEN. Створи файл .env та додай у нього токен бота."
        )

    bot = telebot.TeleBot(token)

    @bot.message_handler(commands=["start"])
    def start(message):
        bot.reply_to(
            message,
            "Привіт! Я echo-бот. Надішли мені повідомлення, "
            "і я повторю його."
        )

    @bot.message_handler(commands=["help"])
    def help_command(message):
        bot.reply_to(
            message,
            "Я echo-бот: надсилай будь-який текст, і я поверну його тобі."
        )

    @bot.message_handler(content_types=["text"])
    def echo(message):
        if message.text.startswith("/"):
            return
        bot.reply_to(message, message.text)

    print("Echo-бот запущено. Для зупинки натисни Ctrl+C.")
    bot.infinity_polling(skip_pending=True)


if __name__ == "__main__":
    main()
