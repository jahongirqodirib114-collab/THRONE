
import aiosqlite
from pathlib import Path


DEFAULT_EMOJIS = {
    "menu.play": "🎮",
    "menu.profile": "👤",
    "menu.shop": "🛒",
    "menu.help": "❓",
    "currency.gold": "🪙",
    "currency.almaz": "💎",
    "currency.koin": "🟡",
    "faction.kron": "👑",
    "faction.soya": "🌑",
    "faction.yakka": "⚔️",
    "rank.bronze": "🥉",
    "rank.silver": "🥈",
    "rank.gold": "🥇",
    "rank.platinum": "🏆",
    "rank.diamond": "💠",
    "rank.crown": "👑",
    "status.creator": "💎",
    "status.elite": "⭐",
    "status.royal": "👑",
    "status.veteran": "🎖️",
    "status.champion": "🏅",
    "status.overlord": "🔥",
    "status.immortal": "♾️",
    "protection.hero": "🦸",
    "protection.armor": "🛡️",
    "protection.helmet": "⛑️",
    "protection.fake_document": "📜",
    "shop.chest": "🎁",
    "clan.icon": "🏰",
    "mission.icon": "📋",
    "game.night": "🌙",
    "game.day": "☀️",
    "game.vote": "🗳️",
}

ROLE_EMOJIS = {
    "role.king": "👑",
    "role.prince": "🤴",
    "role.vizier": "📜",
    "role.commander": "⚔️",
    "role.queen": "👸",
    "role.spy": "🕵️",
    "role.knight": "🛡️",
    "role.civilian": "👤",
    "role.sauron": "🌑",
    "role.angmar": "🦇",
    "role.azog": "👹",
    "role.bolg": "💀",
    "role.shadow_watcher": "👁️",
    "role.false_ambassador": "🎭",
    "role.trail_remover": "🥷",
    "role.hitman": "🗡️",
    "role.cook": "🍲",
    "role.thief": "🦹",
    "role.treasurer": "💰",
}


async def init_db(database_path: str) -> None:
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

        for key, emoji in {**DEFAULT_EMOJIS, **ROLE_EMOJIS}.items():
            await db.execute("""
                INSERT OR IGNORE INTO emoji_settings
                (emoji_key, emoji_value)
                VALUES (?, ?)
            """, (key, emoji))

        await db.commit()


async def get_emoji(database_path: str, emoji_key: str) -> str:
    async with aiosqlite.connect(database_path) as db:
        async with db.execute("""
            SELECT emoji_value
            FROM emoji_settings
            WHERE emoji_key = ?
        """, (emoji_key,)) as cursor:
            row = await cursor.fetchone()

    if row:
        return row[0]

    return DEFAULT_EMOJIS.get(
        emoji_key,
        ROLE_EMOJIS.get(emoji_key, "❔")
    )


async def set_emoji(
    database_path: str,
    emoji_key: str,
    emoji_value: str,
    custom_emoji_id: str | None = None
) -> None:
    async with aiosqlite.connect(database_path) as db:
        await db.execute("""
            INSERT INTO emoji_settings (
                emoji_key,
                emoji_value,
                custom_emoji_id,
                updated_at
            )
            VALUES (?, ?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(emoji_key) DO UPDATE SET
                emoji_value = excluded.emoji_value,
                custom_emoji_id = excluded.custom_emoji_id,
                updated_at = CURRENT_TIMESTAMP
        """, (emoji_key, emoji_value, custom_emoji_id))

        await db.commit()


async def create_user(
    database_path: str,
    user_id: int,
    username: str | None,
    first_name: str,
) -> None:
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


async def get_user(database_path: str, user_id: int):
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
) -> None:
    if gender not in ("male", "female"):
        raise ValueError("Noto‘g‘ri gender qiymati")

    async with aiosqlite.connect(database_path) as db:
        await db.execute(
            """
            UPDATE users
            SET gender = ?
            WHERE user_id = ?
            """,
            (gender, user_id)
        )
        await db.commit()
    
