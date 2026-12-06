
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def subscription_keyboard(channel: str):
    channel_url = f"https://t.me/{channel.lstrip('@')}"

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📢 Kanalga qo‘shilish",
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


def gender_keyboard():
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


def main_menu_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🎮 O‘yinga kirish",
                    callback_data="play"
                )
            ],
            [
                InlineKeyboardButton(
                    text="👤 Shaxsiy kabinet",
                    callback_data="profile"
                ),
                InlineKeyboardButton(
                    text="🛒 Do‘kon",
                    callback_data="shop"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📖 O‘yin qoidalari",
                    callback_data="rules"
                ),
                InlineKeyboardButton(
                    text="🎭 Rollar",
                    callback_data="roles"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🌐 Til",
                    callback_data="language"
                ),
                InlineKeyboardButton(
                    text="❓ Yordam",
                    callback_data="help"
                )
            ]
        ]
    )
