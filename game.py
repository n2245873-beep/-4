from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
import random

router = Router()

TIPS = [
    "Уважно слухай аргументи інших гравців.",
    "Не роби висновків лише за однією фразою.",
    "Пояснюй свою думку спокійно та послідовно.",
    "Стеж за тим, як змінюються голоси під час обговорення.",
    "Пам'ятай: це гра на логіку, спостережливість і командну роботу."
]


@router.message(Command("tips"))
async def tips_command(message: Message):
    tip = random.choice(TIPS)
    await message.answer(f"💡 Порада для гравця:\n{tip}")


@router.message(Command("about"))
async def about_command(message: Message):
    await message.answer(
        "🎲 Mafia Bot — навчальний Telegram-бот про настільну гру «Мафія».\n"
        "Він пояснює правила, знайомить із ролями та дає корисні поради."
    )
