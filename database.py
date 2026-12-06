
import aiosqlite
from pathlib import Path


DEFAULT_EMOJIS = {
    # Asosiy menyu
    "menu.play": "🎮",
    "menu.profile": "👤",
    "menu.shop": "🛒",
    "menu.help": "❓",
    "menu.rules": "📖",
    "menu.roles": "🎭",
    "menu.language": "🌐",

    # Valyutalar
    "currency.gold": "🪙",
    "currency.almaz": "💎",
    "currency.koin": "🟡",

    # Faksiyalar
    "faction.kron": "👑",
    "faction.soya": "🌑",
    "faction.yakka": "⚔️",

    # Reytinglar
    "rank.bronze": "🥉",
    "rank.silver": "🥈",
    "rank.gold": "🥇",
    "rank.platinum": "🏆",
    "rank.diamond": "💠",
    "rank.crown": "👑",

    # Maqomlar
    "status.creator": "💎",
    "status.elite": "⭐",
    "status.royal": "👑",
    "status.veteran": "🎖️",
    "status.champion": "🏅",
    "status.overlord": "🔥",
    "status.immortal": "♾️",

    # Himoyalar
    "protection.hero": "🦸",
    "protection.armor": "🛡️",
    "protection.helmet": "⛑️",
    "protection.fake_document": "📜",

    # Boshqa
    "shop.chest": "🎁",
    "clan.icon": "🏰",
    "mission.icon": "📋",
    "game.night": "🌙",
    "game.day": "☀️",
    "game.vote": "🗳️",
}


ROLE_EMOJIS = {
    # KRON — 8 ta rol
    "role.king": "👑",
    "role.prince": "🤴",
    "role.vizier": "📜",
    "role.commander": "⚔️",
    "role.queen": "👸",
    "role.spy": "🕵️",
    "role.knight": "🛡️",
    "role.civilian": "👤",

    # SOYA — 7 ta rol
    "role.sauron": "🌑",
    "role.angmar": "🦇",
    "role.azog": "👹",
    "role.bolg": "💀",
    "role.shadow_watcher": "👁️",
    "role.false_ambassador": "🎭",
    "role.trail_remover": "🥷",

    # YAKKA — 4 ta rol
    "role.hitman": "🗡️",
    "role.cook": "🍲",
    "role.thief": "🦹",
    "role.treasurer": "💰",
}


ALL_DEFAULT_EMOJIS = {
    **DEFAULT_EMOJIS,
    **ROLE_EMOJIS,
}


async def init_db(database_path: str) -> None:
    """Barcha kerakli jadvallarni yaratadi."""

    Path(database_path).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    async with aiosqlite.connect(database_path) as db:

        await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                first_name TEXT,
                gender TEXT,
                language TEXT DEFAULT 'uz',

                oltin INTEGER NOT NULL DEFAULT 0,
                almaz INTEGER NOT NULL DEFAULT 0,
                koin INTEGER NOT NULL DEFAULT 0,

                xp INTEGER NOT NULL DEFAULT 0,
                level INTEGER NOT NULL DEFAULT 1,

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        await db.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                setting_key TEXT PRIMARY KEY,
                setting_value TEXT NOT NULL
            )
        """)

        await db.execute("""
            CREATE TABLE IF NOT EXISTS emoji_settings (
                emoji_key TEXT PRIMARY KEY,
                emoji_value TEXT NOT NULL,
                custom_emoji_id TEXT,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        await db.execute("""
            CREATE TABLE IF NOT EXISTS groups (
                group_id INTEGER PRIMARY KEY,
                title TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        await db.execute("""
            CREATE TABLE IF NOT EXISTS group_members (
                group_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (group_id, user_id)
            )
        """)

        # Standart emojilarni birinchi marta joylash.
        # CREATOR almashtirgan emojilar ustidan yozilmaydi.
        for key, emoji in ALL_DEFAULT_EMOJIS.items():
            await db.execute("""
                INSERT OR IGNORE INTO emoji_settings (
                    emoji_key,
                    emoji_value
                )
                VALUES (?, ?)
            """, (key, emoji))

        await db.commit()


async def create_user(
    database_path: str,
    user_id: int,
    username: str | None,
    first_name: str
) -> None:
    """Yangi foydalanuvchini bazaga qo'shadi."""

    async with aiosqlite.connect(database_path) as db:
        await db.execute("""
            INSERT OR IGNORE INTO users (
                user_id,
                username,
                first_name
            )
            VALUES (?, ?, ?)
        """, (user_id, username, first_name))

        await db.commit()


async def get_user(
    database_path: str,
    user_id: int
):
    """Foydalanuvchi ma'lumotlarini qaytaradi."""

    async with aiosqlite.connect(database_path) as db:
        db.row_factory = aiosqlite.Row

        async with db.execute("""
            SELECT *
            FROM users
            WHERE user_id = ?
        """, (user_id,)) as cursor:
            row = await cursor.fetchone()

    return dict(row) if row else None


async def set_user_gender(
    database_path: str,
    user_id: int,
    gender: str
) -> bool:
    """Foydalanuvchining jinsini saqlaydi."""

    if gender not in ("male", "female"):
        raise ValueError("Noto'g'ri gender qiymati")

    async with aiosqlite.connect(database_path) as db:
        cursor = await db.execute("""
            UPDATE users
            SET gender = ?
            WHERE user_id = ?
        """, (gender, user_id))

        await db.commit()
        return cursor.rowcount > 0


async def set_language(
    database_path: str,
    user_id: int,
    language: str
) -> bool:
    """Foydalanuvchi tilini o'zgartiradi."""

    async with aiosqlite.connect(database_path) as db:
        cursor = await db.execute("""
            UPDATE users
            SET language = ?
            WHERE user_id = ?
        """, (language, user_id))

        await db.commit()
        return cursor.rowcount > 0


async def add_balance(
    database_path: str,
    user_id: int,
    currency: str,
    amount: int
) -> bool:
    """Foydalanuvchi balansiga mablag' qo'shadi."""

    allowed = {
        "oltin",
        "almaz",
        "koin"
    }

    if currency not in allowed:
        raise ValueError("Noto'g'ri valyuta")

    if amount < 0:
        raise ValueError("Miqdor manfiy bo'lishi mumkin emas")

    async with aiosqlite.connect(database_path) as db:
        cursor = await db.execute(
            f"""
            UPDATE users
            SET {currency} = {currency} + ?
            WHERE user_id = ?
            """,
            (amount, user_id)
        )

        await db.commit()
        return cursor.rowcount > 0


async def set_setting(
    database_path: str,
    key: str,
    value: str
) -> None:
    """Bot sozlamasini saqlaydi."""

    async with aiosqlite.connect(database_path) as db:
        await db.execute("""
            INSERT INTO settings (
                setting_key,
                setting_value
            )
            VALUES (?, ?)
            ON CONFLICT(setting_key)
            DO UPDATE SET setting_value = excluded.setting_value
        """, (key, value))

        await db.commit()


async def get_setting(
    database_path: str,
    key: str,
    default: str | None = None
) -> str | None:
    """Bot sozlamasini oladi."""

    async with aiosqlite.connect(database_path) as db:
        async with db.execute("""
            SELECT setting_value
            FROM settings
            WHERE setting_key = ?
        """, (key,)) as cursor:
            row = await cursor.fetchone()

    return row[0] if row else default


async def get_emoji(
    database_path: str,
    emoji_key: str
) -> str:
    """Emoji qiymatini bazadan oladi."""

    async with aiosqlite.connect(database_path) as db:
        async with db.execute("""
            SELECT emoji_value
            FROM emoji_settings
            WHERE emoji_key = ?
        """, (emoji_key,)) as cursor:
            row = await cursor.fetchone()

    if row:
        return row[0]

    return ALL_DEFAULT_EMOJIS.get(emoji_key, "❔")


async def get_custom_emoji_id(
    database_path: str,
    emoji_key: str
) -> str | None:
    """Telegram Premium emoji ID sini qaytaradi."""

    async with aiosqlite.connect(database_path) as db:
        async with db.execute("""
            SELECT custom_emoji_id
            FROM emoji_settings
            WHERE emoji_key = ?
        """, (emoji_key,)) as cursor:
            row = await cursor.fetchone()

    return row[0] if row else None


async def set_emoji(
    database_path: str,
    emoji_key: str,
    emoji_value: str,
    custom_emoji_id: str | None = None
) -> None:
    """CREATOR almashtirgan emojini saqlaydi."""

    if emoji_key not in ALL_DEFAULT_EMOJIS:
        raise ValueError("Bunday emoji kaliti mavjud emas")

    if not emoji_value:
        raise ValueError("Emoji bo'sh bo'lishi mumkin emas")

    async with aiosqlite.connect(database_path) as db:
        await db.execute("""
            INSERT INTO emoji_settings (
                emoji_key,
                emoji_value,
                custom_emoji_id,
                updated_at
            )
            VALUES (?, ?, ?, CURRENT_TIMESTAMP)

            ON CONFLICT(emoji_key)
            DO UPDATE SET
                emoji_value = excluded.emoji_value,
                custom_emoji_id = excluded.custom_emoji_id,
                updated_at = CURRENT_TIMESTAMP
        """, (
            emoji_key,
            emoji_value,
            custom_emoji_id
        ))

        await db.commit()


async def get_all_emojis(
    database_path: str
) -> dict:
    """Barcha emojilarni kalitlari bilan qaytaradi."""

    async with aiosqlite.connect(database_path) as db:
        async with db.execute("""
            SELECT emoji_key, emoji_value, custom_emoji_id
            FROM emoji_settings
            ORDER BY emoji_key
        """) as cursor:
            rows = await cursor.fetchall()

    return {
        row[0]: {
            "emoji": row[1],
            "custom_emoji_id": row[2]
        }
        for row in rows
            }
    
