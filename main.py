import asyncio
import logging

from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from handlers.start import router as start_router
from handlers.rules import router as rules_router
from handlers.roles import router as roles_router
from handlers.game import router as game_router


async def main():
    logging.basicConfig(level=logging.INFO)

    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Підключаємо окремі роутери
    dp.include_router(start_router)
    dp.include_router(rules_router)
    dp.include_router(roles_router)
    dp.include_router(game_router)

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
