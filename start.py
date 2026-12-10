from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

router = Router()


@router.message(CommandStart())
async def start_command(message: Message):
    await message.answer(
        "🕵️ Вітаю у Mafia Bot!\n\n"
        "Тут ти можеш дізнатися правила гри, ролі та отримати підказки.\n"
        "Команди: /rules, /roles, /tips, /help"
    )


@router.message(Command("help"))
async def help_command(message: Message):
    await message.answer(
        "📋 Доступні команди:\n"
        "/start — головне меню\n"
        "/rules — правила мафії\n"
        "/roles — список ролей\n"
        "/tips — поради для гравців\n"
        "/help — ця довідка"
    )
