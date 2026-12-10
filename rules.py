from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()


@router.message(Command("rules"))
async def rules_command(message: Message):
    await message.answer(
        "📜 <b>Основні правила гри «Мафія»</b>\n\n"
        "1. Гравці отримують таємні ролі.\n"
        "2. Уночі мафія та інші спеціальні ролі виконують свої ігрові дії.\n"
        "3. Удень усі обговорюють події та голосують.\n"
        "4. Мета мирних жителів — знайти мафію.\n"
        "5. Мета мафії — залишитися непоміченою та отримати перевагу.\n"
        "6. Перемагає команда, яка виконає свою ігрову мету.",
        parse_mode="HTML"
    )
