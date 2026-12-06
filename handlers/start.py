
from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.exceptions import TelegramBadRequest

from config import load_config
from database import create_user
from keyboards import (
    subscription_keyboard,
    gender_keyboard,
    main_menu_keyboard,
)

router = Router()
config = load_config()


async def is_subscribed(bot, user_id: int) -> bool:
    try:
        member = await bot.get_chat_member(
            chat_id=config.official_channel,
            user_id=user_id
        )
        return member.status in ("member", "administrator", "creator")
    except TelegramBadRequest:
        return False


@router.message(CommandStart())
async def start_handler(message: Message):
    await create_user(
        config.database_path,
        message.from_user.id,
        message.from_user.username,
        message.from_user.first_name
    )

    if not await is_subscribed(
        message.bot,
        message.from_user.id
    ):
        await message.answer(
            "👑 <b>THRONE olamiga xush kelibsiz!</b>\n\n"
            "Davom etish uchun rasmiy kanalimizga obuna bo‘ling.",
            reply_markup=subscription_keyboard(
                config.official_channel
            )
        )
        return

    await message.answer(
        "Jinsingizni tanlang:",
        reply_markup=gender_keyboard()
    )


@router.callback_query(F.data == "check_subscription")
async def check_subscription_handler(callback: CallbackQuery):
    if not await is_subscribed(
        callback.bot,
        callback.from_user.id
    ):
        await callback.answer(
            "Avval kanalga obuna bo‘ling!",
            show_alert=True
        )
        return

    await callback.message.edit_text(
        "Jinsingizni tanlang:",
        reply_markup=gender_keyboard()
    )
    await callback.answer()


@router.callback_query(
    F.data.in_({"gender_male", "gender_female"})
)
async def gender_handler(callback: CallbackQuery):
    gender = (
        "male"
        if callback.data == "gender_male"
        else "female"
    )

    await callback.answer()

    # Jinsni bazaga saqlash keyingi bosqichda ulanadi.
    await callback.message.edit_text(
        "👑 <b>THRONE olamiga xush kelibsiz!</b>\n\n"
        "Asosiy menyu:",
        reply_markup=main_menu_keyboard()
    )
  
