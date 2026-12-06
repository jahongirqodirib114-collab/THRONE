
import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    bot_token: str
    creator_id: int
    official_channel: str
    database_path: str


def load_config() -> Config:
    bot_token = os.getenv("BOT_TOKEN", "").strip()
    creator_id = os.getenv("CREATOR_ID", "").strip()

    if not bot_token:
        raise ValueError("BOT_TOKEN .env faylida ko'rsatilmagan!")

    if not creator_id:
        raise ValueError("CREATOR_ID .env faylida ko'rsatilmagan!")

    if not creator_id.isdigit():
        raise ValueError("CREATOR_ID faqat raqamlardan iborat bo'lishi kerak!")

    database_path = os.getenv(
        "DATABASE_PATH",
        "data/throne.db"
    ).strip()

    Path(database_path).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    return Config(
        bot_token=bot_token,
        creator_id=int(creator_id),
        official_channel=os.getenv(
            "OFFICIAL_CHANNEL",
            "@THRONE_Game"
        ).strip(),
        database_path=database_path
    )
  
