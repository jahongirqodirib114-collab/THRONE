
import re
from datetime import datetime, timedelta, timezone

import aiosqlite
from aiogram import Router, F
from aiogram.enums import ChatType
from aiogram.exceptions import TelegramAPIError
from aiogram.types import Message

from config import load_config


router = Router()
config = load_config()

LOBBY_DURATION_SECONDS = 360
MIN_PLAYERS = 2
MAX_PLAYERS = 50


def current_time() -> datetime:
    return datetime.now(timezone.utc)


def format_time(value: datetime) -> str:
    return value.astimezone(timezone.utc).isoformat()


def parse_time(value: str) -> datetime:
    return datetime.fromisoformat(value)


async def connect():
    return await aiosqlite.connect(config.database_path)


async def init_lobby_tables():
    async with await connect() as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS game_lobbies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                group_id INTEGER NOT NULL,
                creator_id INTEGER NOT NULL,
                status TEXT NOT NULL DEFAULT 'lobby',
                created_at TEXT NOT NULL,
                expires_at TEXT NOT NULL,
                started_at TEXT
            )
        """)

        await db.execute("""
            CREATE TABLE IF NOT EXISTS game_lobby_players (
                lobby_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                username TEXT,
                first_name TEXT NOT NULL,
                joined_at TEXT NOT NULL,
                PRIMARY KEY (lobby_id, user_id),
                FOREIGN KEY (lobby_id)
                    REFERENCES game_lobbies(id)
                    ON DELETE CASCADE
            )
        """)

        await db.execute("""
            CREATE INDEX IF NOT EXISTS idx_lobby_group_status
            ON game_lobbies(group_id, status)
        """)

        await db.commit()


async def is_group_admin(message: Message) -> bool:
    if message.from_user is None:
        return False

    try:
        member = await message.bot.get_chat_member(
            chat_id=message.chat.id,
            user_id=message.from_user.id,
        )
        return member.status in ("creator", "administrator")
    except TelegramAPIError:
        return False


def is_group(message: Message) -> bool:
    return message.chat.type in (
        ChatType.GROUP,
        ChatType.SUPERGROUP,
    )


async def expire_old_lobbies(group_id: int):
    now = format_time(current_time())

    async with await connect() as db:
        await db.execute("""
            UPDATE game_lobbies
            SET status = 'expired'
            WHERE group_id = ?
              AND status = 'lobby'
              AND expires_at <= ?
        """, (group_id, now))

        await db.commit()


async def get_active_lobby(group_id: int):
    await expire_old_lobbies(group_id)

    async with await connect() as db:
        cursor = await db.execute("""
            SELECT id, group_id, creator_id, status,
                   created_at, expires_at
            FROM game_lobbies
            WHERE group_id = ?
              AND status IN ('lobby', 'ready')
            ORDER BY id DESC
            LIMIT 1
        """, (group_id,))

        return await cursor.fetchone()


async def get_lobby_players(lobby_id: int):
    async with await connect() as db:
        cursor = await db.execute("""
            SELECT user_id, username, first_name
            FROM game_lobby_players
            WHERE lobby_id = ?
            ORDER BY joined_at ASC
        """, (lobby_id,))

        return await cursor.fetchall()


async def create_lobby(
    group_id: int,
    creator_id: int,
) -> int:
    now = current_time()
    expires = now + timedelta(
        seconds=LOBBY_DURATION_SECONDS
    )

    async with await connect() as db:
        cursor = await db.execute("""
            INSERT INTO game_lobbies (
                group_id,
                creator_id,
                status,
                created_at,
                expires_at
            )
            VALUES (?, ?, 'lobby', ?, ?)
        """, (
            group_id,
            creator_id,
            format_time(now),
            format_time(expires),
        ))

        lobby_id = cursor.lastrowid
        await db.commit()

        return lobby_id


async def add_lobby_player(
    lobby_id: int,
    user_id: int,
    username: str | None,
    first_name: str,
):
    async with await connect() as db:
        cursor = await db.execute("""
            SELECT status, expires_at
            FROM game_lobbies
            WHERE id = ?
        """, (lobby_id,))

        lobby = await cursor.fetchone()

        if lobby is None:
            return False, "O'yin xonasi topilmadi."

        status, expires_at = lobby

        if status != "lobby":
            return False, "Bu lobbyga qo'shilish yopilgan."

        if parse_time(expires_at) <= current_time():
            await db.execute("""
                UPDATE game_lobbies
                SET status = 'expired'
                WHERE id = ?
            """, (lobby_id,))
            await db.commit()
            return False, "Lobby vaqti tugagan."

        cursor = await db.execute("""
            SELECT COUNT(*)
            FROM game_lobby_players
            WHERE lobby_id = ?
        """, (lobby_id,))

        player_count = (await cursor.fetchone())[0]

        if player_count >= MAX_PLAYERS:
            return False, "Lobbyda maksimal 50 ta o'yinchi bo'lishi mumkin."

        cursor = await db.execute("""
            SELECT 1
            FROM game_lobby_players
            WHERE lobby_id = ? AND user_id = ?
        """, (lobby_id, user_id))

        if await cursor.fetchone():
            return False, "Siz allaqachon o'yinga qo'shilgansiz."

        await db.execute("""
            INSERT INTO game_lobby_players (
                lobby_id,
                user_id,
                username,
                first_name,
                joined_at
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            lobby_id,
            user_id,
            username,
            first_name,
            format_time(current_time()),
        ))

        await db.commit()

        return True, "Siz o'yinga muvaffaqiyatli qo'shildingiz."


async def remove_lobby_player(
    lobby_id: int,
    user_id: int,
):
    async with await connect() as db:
        cursor = await db.execute("""
            SELECT status
            FROM game_lobbies
            WHERE id = ?
        """, (lobby_id,))

        lobby = await cursor.fetchone()

        if lobby is None or lobby[0] != "lobby":
            return False, "Bu lobbyda chiqish mumkin emas."

        cursor = await db.execute("""
            DELETE FROM game_lobby_players
            WHERE lobby_id = ? AND user_id = ?
        """, (lobby_id, user_id))

        await db.commit()

        if cursor.rowcount == 0:
            return False, "Siz lobbyda mavjud emassiz."

        return True, "Siz o'yindan chiqdingiz."


async def cancel_lobby(lobby_id: int):
    async with await connect() as db:
        await db.execute("""
            UPDATE game_lobbies
            SET status = 'cancelled'
            WHERE id = ? AND status IN ('lobby', 'ready')
        """, (lobby_id,))

        await db.commit()


async def mark_lobby_ready(lobby_id: int):
    async with await connect() as db:
        cursor = await db.execute("""
            SELECT status
            FROM game_lobbies
            WHERE id = ?
        """, (lobby_id,))

        lobby = await cursor.fetchone()

        if lobby is None or lobby[0] != "lobby":
            return False

        cursor = await db.execute("""
            SELECT COUNT(*)
            FROM game_lobby_players
            WHERE lobby_id = ?
        """, (lobby_id,))

        count = (await cursor.fetchone())[0]

        if count < MIN_PLAYERS:
            return False

        await db.execute("""
            UPDATE game_lobbies
            SET status = 'ready',
                started_at = ?
            WHERE id = ?
        """, (format_time(current_time()), lobby_id))

        await db.commit()
        return True


def lobby_text(
    lobby_id: int,
    players: list,
    expires_at: str,
) -> str:
    expires = parse_time(expires_at)
    remaining = max(
        0,
        int((expires - current_time()).total_seconds()),
    )

    minutes = remaining // 60
    seconds = remaining % 60

    player_lines = []

    for index, player in enumerate(players, start=1):
        user_id, username, first_name = player

        if username:
            player_name = f"@{username}"
        else:
            player_name = first_name

        player_lines.append(
            f"{index}. {player_name}"
        )

    if not player_lines:
        player_lines.append("Hozircha o'yinchilar yo'q.")

    return (
        "👑 <b>THRONE — O'YIN LOBBYSI</b>\n\n"
        f"🆔 Xona: <code>{lobby_id}</code>\n"
        f"👥 O'yinchilar: <b>{len(players)}/{MAX_PLAYERS}</b>\n"
        f"⏳ Qolgan vaqt: <b>{minutes}:{seconds:02d}</b>\n\n"
        "<b>O'yinchilar ro'yxati:</b>\n"
        + "\n".join(player_lines)
        + "\n\n"
        "Qo'shilish: /join\n"
        "Chiqish: /leave\n"
        "Holat: /status\n"
        "Boshlash: /StartGame"
    )


@router.message(
    F.text.regexp(
        re.compile(
            r"^/(newgame|join|leave|status|startgame|stopgame)"
            r"(?:@\w+)?(?:\s|$)",
            re.IGNORECASE,
        )
    )
)
async def game_lobby_handler(message: Message):
    if not is_group(message):
        await message.answer(
            "Bu buyruqlar faqat guruhlarda ishlaydi."
        )
        return

    await init_lobby_tables()

    command = message.text.split()[0]
    command = command.split("@")[0].lower()

    user = message.from_user

    if user is None:
        return

    # --------------------------------------
    # /NEWGAME
    # --------------------------------------

    if command == "/newgame":
        if not await is_group_admin(message):
            await message.answer(
                "❌ Yangi o'yin ochish uchun guruh administratori bo'lishingiz kerak."
            )
            return

        existing = await get_active_lobby(message.chat.id)

        if existing:
            await message.answer(
                "⚠️ Bu guruhda allaqachon faol lobby mavjud."
            )
            return

        lobby_id = await create_lobby(
            group_id=message.chat.id,
            creator_id=user.id,
        )

        await add_lobby_player(
            lobby_id=lobby_id,
            user_id=user.id,
            username=user.username,
            first_name=user.first_name,
        )

        lobby = await get_active_lobby(message.chat.id)
        players = await get_lobby_players(lobby_id)

        await message.answer(
            lobby_text(
                lobby_id,
                players,
                lobby[5],
            ),
            parse_mode="HTML",
        )
        return

    # --------------------------------------
    # /JOIN
    # --------------------------------------

    if command == "/join":
        lobby = await get_active_lobby(message.chat.id)

        if lobby is None:
            await message.answer(
                "❌ Hozir faol lobby mavjud emas."
            )
            return

        success, result = await add_lobby_player(
            lobby_id=lobby[0],
            user_id=user.id,
            username=user.username,
            first_name=user.first_name,
        )

        await message.answer(
            ("✅ " if success else "⚠️ ") + result
        )

        if success:
            players = await get_lobby_players(lobby[0])
            await message.answer(
                lobby_text(
                    lobby[0],
                    players,
                    lobby[5],
                ),
                parse_mode="HTML",
            )
        return

    # --------------------------------------
    # /LEAVE
    # --------------------------------------

    if command == "/leave":
        lobby = await get_active_lobby(message.chat.id)

        if lobby is None:
            await message.answer(
                "❌ Faol lobby mavjud emas."
            )
            return

        success, result = await remove_lobby_player(
            lobby_id=lobby[0],
            user_id=user.id,
        )

        await message.answer(
            ("✅ " if success else "⚠️ ") + result
        )

        if success:
            players = await get_lobby_players(lobby[0])
            await message.answer(
                lobby_text(
                    lobby[0],
                    players,
                    lobby[5],
                ),
                parse_mode="HTML",
            )
        return

    # --------------------------------------
    # /STATUS
    # --------------------------------------

    if command == "/status":
        lobby = await get_active_lobby(message.chat.id)

        if lobby is None:
            await message.answer(
                "❌ Hozir faol lobby mavjud emas."
            )
            return

        players = await get_lobby_players(lobby[0])

        await message.answer(
            lobby_text(
                lobby[0],
                players,
                lobby[5],
            ),
            parse_mode="HTML",
        )
        return

    # --------------------------------------
    # /STARTGAME
    # --------------------------------------

    if command == "/startgame":
        if not await is_group_admin(message):
            await message.answer(
                "❌ O'yinni boshlash uchun guruh administratori bo'lishingiz kerak."
            )
            return

        lobby = await get_active_lobby(message.chat.id)

        if lobby is None:
            await message.answer(
                "❌ Boshlash uchun faol lobby mavjud emas."
            )
            return

        players = await get_lobby_players(lobby[0])

        if len(players) < MIN_PLAYERS:
            await message.answer(
                f"❌ O'yinni boshlash uchun kamida "
                f"{MIN_PLAYERS} ta o'yinchi kerak."
            )
            return

        success = await mark_lobby_ready(lobby[0])

        if not success:
            await message.answer(
                "❌ Lobby holatini o'zgartirib bo'lmadi."
            )
            return

        await message.answer(
            "👑 <b>THRONE LOBBYSI YOPILDI!</b>\n\n"
            f"👥 O'yinchilar: <b>{len(players)}</b>\n"
            "✅ O'yin boshlash bosqichiga tayyor.\n\n"
            "Keyingi bosqichda rollar taqsimlanadi.",
            parse_mode="HTML",
        )
        return

    # --------------------------------------
    # /STOPGAME
    # --------------------------------------

    if command == "/stopgame":
        if not await is_group_admin(message):
            await message.answer(
                "❌ O'yinni to'xtatish uchun guruh administratori bo'lishingiz kerak."
            )
            return

        lobby = await get_active_lobby(message.chat.id)

        if lobby is None:
            await message.answer(
                "❌ To'xtatiladigan faol lobby mavjud emas."
            )
            return

        await cancel_lobby(lobby[0])

        await message.answer(
            "🛑 <b>THRONE LOBBYSI BEKOR QILINDI.</b>",
            parse_mode="HTML",
)
      
