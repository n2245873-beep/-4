from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()


@router.message(Command("roles"))
async def roles_command(message: Message):
    await message.answer(
        "🎭 <b>Ролі у грі «Мафія»</b>\n\n"
        "🕶 <b>Мафія</b> — команда, яка намагається перехитрити мирних.\n"
        "🙂 <b>Мирний житель</b> — шукає мафію під час обговорення.\n"
        "🕵️ <b>Комісар</b> — спеціальна роль, яка може перевіряти гравців за правилами ведучого.\n"
        "🩺 <b>Лікар</b> — може захистити одного гравця за правилами конкретної партії.\n"
        "🎙 <b>Ведучий</b> — пояснює правила та керує перебігом партії.",
        parse_mode="HTML"
    )
