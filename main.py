
import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config import load_config
from database import init_db

from handlers.start import router as start_router
from handlers.game_lobby import (
    router as game_lobby_router,
    init_lobby_tables,
)


async def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

    config = load_config()

    # Ma'lumotlar bazasini tayyorlash
    await init_db(config.database_path)

    # O'yin lobby jadvallarini tayyorlash
    await init_lobby_tables()

    # Telegram bot
    bot = Bot(
        token=config.bot_token,
        default=DefaultBotProperties(
            parse_mode=ParseMode.HTML
        ),
    )

    # Dispatcher
    dp = Dispatcher()

    # Handlerlarni ulash
    dp.include_router(start_router)
    dp.include_router(game_lobby_router)

    logging.info("THRONE bot ishga tushdi!")

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
    
