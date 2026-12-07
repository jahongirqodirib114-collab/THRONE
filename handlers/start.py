
from typing import Sequence

from role_assignment import assign_roles
from roles import ROLES


MAX_SPECIAL_ROLES = 19


def get_civilian_role_key() -> str:
    """ROLES ichidan Tinch aholi rolining kalitini topadi."""

    for role_key, role in ROLES.items():
        if role.name.strip().lower() == "tinch aholi":
            return role_key

    raise ValueError(
        "roles.py ichida 'Tinch aholi' roli topilmadi."
    )


def prepare_game_roles(player_ids: Sequence[int]) -> dict:
    """
    O'yinchilarga rollarni taqsimlash.

    19 nafargacha:
        Mavjud rollar o'yinchilarga beriladi.

    19 nafardan oshsa:
        19 ta asosiy rol beriladi,
        qolgan o'yinchilar Tinch aholi bo'ladi.
    """

    players = list(player_ids)

    if len(players) < 2:
        raise ValueError(
            "O'yinni boshlash uchun kamida 2 nafar o'yinchi kerak."
        )

    if len(set(players)) != len(players):
        raise ValueError(
            "O'yinchilar ro'yxatida takroriy ID mavjud."
        )

    if len(ROLES) != MAX_SPECIAL_ROLES:
        raise ValueError(
            f"ROLES ichida {MAX_SPECIAL_ROLES} ta rol bo'lishi kerak. "
            f"Hozir {len(ROLES)} ta."
        )

    role_keys = list(ROLES.keys())
    civilian_key = get_civilian_role_key()

    if len(players) > MAX_SPECIAL_ROLES:
        civilian_count = len(players) - MAX_SPECIAL_ROLES

        role_keys.extend(
            [civilian_key] * civilian_count
        )

    return assign_roles(players, role_keys)


def get_assigned_role(player_id: int, assignments: dict):
    """O'yinchining berilgan rolini qaytaradi."""

    return assignments.get(player_id)
    
