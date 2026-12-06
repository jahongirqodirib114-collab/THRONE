
from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.exceptions import TelegramBadRequest

from config import load_config
from database import (
    create_user,
    get_user,
    set_user_gender,
)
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

        return (
            member.status in ("member", "administrator", "creator")
            or (
                member.status == "restricted"
                and member.is_member
            )
        )

    except TelegramBadRequest:
        return False


async def show_next_step(message: Message, user_id: int):
    user = await get_user(
        config.database_path,
        user_id
    )

    if user and user.get("gender"):
        await message.answer(
            "👑 <b>THRONE olamiga xush kelibsiz!</b>\n\n"
            "Asosiy menyu:",
            reply_markup=await main_menu_keyboard()
        )
    else:
        await message.answer(
            "Jinsingizni tanlang:",
            reply_markup=await gender_keyboard()
        )


@router.message(CommandStart())
async def start_handler(message: Message):
    user = message.from_user

    await create_user(
        config.database_path,
        user.id,
        user.username,
        user.first_name
    )

    if not await is_subscribed(message.bot, user.id):
        await message.answer(
            "👑 <b>THRONE olamiga xush kelibsiz!</b>\n\n"
            "Davom etish uchun rasmiy kanalimizga obuna bo‘ling.",
            reply_markup=await subscription_keyboard(
                config.official_channel
            )
        )
        return

    await show_next_step(message, user.id)


@router.callback_query(F.data == "check_subscription")
async def check_subscription_handler(callback: CallbackQuery):
    if not await is_subscribed(
        callback.bot,
        callback.from_user.id
    ):
        await callback.answer(
            "Avval rasmiy kanalga obuna bo‘ling!",
            show_alert=True
        )
        return

    await callback.answer("Obuna tasdiqlandi!")

    await show_next_step(
        callback.message,
        callback.from_user.id
    )


@router.callback_query(
    F.data.in_({"gender_male", "gender_female"})
)
async def gender_handler(callback: CallbackQuery):
    if not await is_subscribed(
        callback.bot,
        callback.from_user.id
    ):
        await callback.answer(
            "Davom etish uchun kanalga obuna bo‘ling!",
            show_alert=True
        )
        return

    gender = (
        "male"
        if callback.data == "gender_male"
        else "female"
    )

    saved = await set_user_gender(
        config.database_path,
        callback.from_user.id,
        gender
    )

    if not saved:
        await callback.answer(
            "Profil topilmadi. /start buyrug‘ini yuboring.",
            show_alert=True
        )
        return

    await callback.answer("Tanlov saqlandi!")

    await callback.message.edit_text(
        "👑 <b>THRONE olamiga xush kelibsiz!</b>\n\n"
        "Asosiy menyu:",
        reply_markup=await main_menu_keyboard()
    )
    
