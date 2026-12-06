
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from database import get_emoji
from config import load_config

config = load_config()


async def emoji(key: str) -> str:
    return await get_emoji(config.database_path, key)


async def subscription_keyboard(channel: str):
    channel_url = f"https://t.me/{channel.lstrip('@')}"

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=f"{await emoji('menu.help')} Kanalga qo‘shilish",
                    url=channel_url
                )
            ],
            [
                InlineKeyboardButton(
                    text="✅ Obuna bo‘ldim",
                    callback_data="check_subscription"
                )
            ]
        ]
    )


async def gender_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="👨 Erkak",
                    callback_data="gender_male"
                ),
                InlineKeyboardButton(
                    text="👩 Ayol",
                    callback_data="gender_female"
                )
            ]
        ]
    )


async def main_menu_keyboard():
    play = await emoji("menu.play")
    profile = await emoji("menu.profile")
    shop = await emoji("menu.shop")
    rules = await emoji("menu.rules")
    roles = await emoji("menu.roles")
    language = await emoji("menu.language")
    help_emoji = await emoji("menu.help")

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=f"{play} O‘yinga kirish",
                    callback_data="play"
                )
            ],
            [
                InlineKeyboardButton(
                    text=f"{profile} Shaxsiy kabinet",
                    callback_data="profile"
                ),
                InlineKeyboardButton(
                    text=f"{shop} Do‘kon",
                    callback_data="shop"
                )
            ],
            [
                InlineKeyboardButton(
                    text=f"{rules} O‘yin qoidalari",
                    callback_data="rules"
                ),
                InlineKeyboardButton(
                    text=f"{roles} Rollar",
                    callback_data="roles"
                )
            ],
            [
                InlineKeyboardButton(
                    text=f"{language} Til",
                    callback_data="language"
                ),
                InlineKeyboardButton(
                    text=f"{help_emoji} Yordam",
                    callback_data="help"
                )
            ]
        ]
    )
    
