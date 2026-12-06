
"""
THRONE — Rollar tizimi

KRON: 8 ta rol
SOYA: 7 ta rol
YAKKA: 4 ta rol

Jami: 19 ta rol.
"""

FACTIONS = {
    "KRON": {
        "name": "KRON",
        "emoji_key": "faction.kron",
    },
    "SOYA": {
        "name": "SOYA",
        "emoji_key": "faction.soya",
    },
    "YAKKA": {
        "name": "YAKKA",
        "emoji_key": "faction.yakka",
    },
}


ROLES = {

    # ==================================================
    # KRON — 8 TA ROL
    # ==================================================

    "king": {
        "name": "Shoh",
        "faction": "KRON",
        "emoji_key": "role.king",
        "description": (
            "Shoh har kecha ikkita harakatdan bittasini tanlaydi: "
            "bir o‘yinchini tekshirish yoki o‘ldirish. "
            "Bir kechada faqat bitta harakatni bajarishi mumkin. "
            "Birini tanlagach, ikkinchisi shu kecha uchun yopiladi."
        ),
        "actions": ["inspect", "kill"],
    },

    "prince": {
        "name": "Shahzoda",
        "faction": "KRON",
        "emoji_key": "role.prince",
        "description": (
            "Shoh halok bo‘lsa, Shahzoda taxtni egallaydi "
            "va Shohning tekshirish qobiliyatini meros oladi."
        ),
        "actions": ["inherit_king_inspection"],
    },

    "vizier": {
        "name": "Vazir",
        "faction": "KRON",
        "emoji_key": "role.vizier",
        "description": (
            "Vazirning batafsil vazifasi mavjud loyiha yozuvlarida "
            "hozircha tiklanmagan."
        ),
        "actions": [],
    },

    "commander": {
        "name": "Bosh qo‘mondon",
        "faction": "KRON",
        "emoji_key": "role.commander",
        "description": (
            "Bosh qo‘mondon tunda Shohni himoya qiladi. "
            "Uning himoyasi mutlaq emas va barcha hujumlarni "
            "to‘xtata olmaydi."
        ),
        "actions": ["protect_king"],
    },

    "queen": {
        "name": "Malika",
        "faction": "KRON",
        "emoji_key": "role.queen",
        "description": (
            "Malika har kecha bitta o‘yinchiga 500 Gold yuboradi."
        ),
        "actions": ["send_gold"],
        "gold_amount": 500,
    },

    "spy": {
        "name": "Ayg‘oqchi",
        "faction": "KRON",
        "emoji_key": "role.spy",
        "description": (
            "Ayg‘oqchining batafsil vazifasi mavjud loyiha "
            "yozuvlarida hozircha tiklanmagan."
        ),
        "actions": [],
    },

    "knight": {
        "name": "Ritsar",
        "faction": "KRON",
        "emoji_key": "role.knight",
        "description": (
            "Ritsarning batafsil vazifasi mavjud loyiha "
            "yozuvlarida hozircha tiklanmagan."
        ),
        "actions": [],
    },

    "civilian": {
        "name": "Tinch aholi",
        "faction": "KRON",
        "emoji_key": "role.civilian",
        "description": (
            "Tinch aholi kunduzgi muhokama va ovoz berishda "
            "qatnashadi. Tunda maxsus harakat bajarmaydi."
        ),
        "actions": [],
    },


    # ==================================================
    # SOYA — 7 TA ROL
    # ==================================================

    "sauron": {
        "name": "Sauron",
        "faction": "SOYA",
        "emoji_key": "role.sauron",
        "description": (
            "Sauron tirik bo‘lsa, SOYA hujumida nishonni "
            "faqat uning o‘zi tanlaydi."
        ),
        "actions": ["choose_shadow_target"],
        "attack_priority": 1,
    },

    "angmar": {
        "name": "Angmar",
        "faction": "SOYA",
        "emoji_key": "role.angmar",
        "description": (
            "Sauron tirikligida SOYA hujumiga qo‘shimcha ovoz beradi. "
            "Sauron halok bo‘lsa, hujum huquqi Angmarga o‘tadi."
        ),
        "actions": ["shadow_extra_vote", "shadow_attack_if_leader"],
        "attack_priority": 2,
    },

    "azog": {
        "name": "Azog",
        "faction": "SOYA",
        "emoji_key": "role.azog",
        "description": (
            "Sauron tirikligida SOYA hujumiga qo‘shimcha ovoz beradi. "
            "Angmar ham halok bo‘lsa, hujum huquqi Azogga o‘tadi."
        ),
        "actions": ["shadow_extra_vote", "shadow_attack_if_leader"],
        "attack_priority": 3,
    },

    "bolg": {
        "name": "Bolg",
        "faction": "SOYA",
        "emoji_key": "role.bolg",
        "description": (
            "Sauron tirikligida SOYA hujumiga qo‘shimcha ovoz beradi. "
            "Sauron, Angmar va Azog halok bo‘lsa, "
            "hujum huquqi Bolgga o‘tadi."
        ),
        "actions": ["shadow_extra_vote", "shadow_attack_if_leader"],
        "attack_priority": 4,
    },

    "shadow_watcher": {
        "name": "Soya kuzatuvchisi",
        "faction": "SOYA",
        "emoji_key": "role.shadow_watcher",
        "description": (
            "Har kecha bitta o‘yinchini tanlaydi. "
            "Tanlangan o‘yinchining oldiga kimdir kelgan-kelmaganini "
            "biladi. Agar tashrif bo‘lsa, tashrif buyurgan shaxsning "
            "kimligini emas, faqat uning rolini aniqlaydi. "
            "Natija faqat Soya kuzatuvchisiga maxfiy yuboriladi."
        ),
        "actions": ["observe_visitors"],
    },

    "false_ambassador": {
        "name": "Soxta elchi",
        "faction": "SOYA",
        "emoji_key": "role.false_ambassador",
        "description": (
            "Tekshiruvchi o‘yinchiga o‘zining haqiqiy rolini "
            "emas, soxta rolini ko‘rsatadi."
        ),
        "actions": ["hide_true_role"],
    },

    "trail_remover": {
        "name": "Iz yo‘qotuvchi",
        "faction": "SOYA",
        "emoji_key": "role.trail_remover",
        "description": (
            "Iz yo‘qotuvchining batafsil vazifasi mavjud loyiha "
            "yozuvlarida hozircha tiklanmagan."
        ),
        "actions": [],
    },


    # ==================================================
    # YAKKA — 4 TA ROL
    # ==================================================

    "hitman": {
        "name": "Yollanma qotil",
        "faction": "YAKKA",
        "emoji_key": "role.hitman",
        "description": (
            "Yollanma qotilning batafsil vazifasi mavjud loyiha "
            "yozuvlarida hozircha tiklanmagan."
        ),
        "actions": [],
    },

    "cook": {
        "name": "Oshpaz",
        "faction": "YAKKA",
        "emoji_key": "role.cook",
        "description": (
            "Oshpaz tanlagan o‘yinchiga uchta taom taklif qiladi. "
            "Ulardan bittasi tasodifiy zaharlangan bo‘ladi. "
            "Oshpaz qaysi taom zaharli ekanini bilmaydi "
            "va uni o‘zi tanlamaydi. Taomlardan birini "
            "tanlangan o‘yinchi tanlaydi."
        ),
        "actions": ["serve_three_dishes"],
    },

    "thief": {
        "name": "O‘g‘ri",
        "faction": "YAKKA",
        "emoji_key": "role.thief",
        "description": (
            "O‘g‘rining batafsil vazifasi mavjud loyiha "
            "yozuvlarida hozircha tiklanmagan."
        ),
        "actions": [],
    },

    "treasurer": {
        "name": "Xazinachi",
        "faction": "YAKKA",
        "emoji_key": "role.treasurer",
        "description": (
            "Xazinachining batafsil vazifasi mavjud loyiha "
            "yozuvlarida hozircha tiklanmagan."
        ),
        "actions": [],
    },
}


# ======================================================
# SOYA HUJUMI QOIDALARI
# ======================================================

SOYA_LEADERS = [
    "sauron",
    "angmar",
    "azog",
    "bolg",
]


SOYA_ATTACK_RULES = {
    "sauron_alive": (
        "Sauron tirik bo‘lsa, hujum nishonini faqat Sauron tanlaydi. "
        "Angmar, Azog va Bolg qo‘shimcha ovoz beradi."
    ),
    "leader_order": SOYA_LEADERS,
    "transfer_rule": (
        "Sauron halok bo‘lsa, hujum huquqi navbat bilan "
        "keyingi tirik rahbarga o‘tadi."
    ),
}


# ======================================================
# UMUMIY O‘YIN QOIDALARI
# ======================================================

GENERAL_RULES = {
    "night_death_role_reveal": (
        "Tunda halok bo‘lgan o‘yinchining roli ertalab e'lon qilinadi."
    ),
    "dead_player_actions": (
        "Halok bo‘lgan o‘yinchi o‘yin tugaguncha "
        "o‘yin harakatlari va ovoz berishda qatnashmaydi."
    ),
}


# ======================================================
# YORDAMCHI FUNKSIYALAR
# ======================================================

def get_role(role_id: str):
    return ROLES.get(role_id)


def get_roles_by_faction(faction: str) -> dict:
    return {
        role_id: role
        for role_id, role in ROLES.items()
        if role["faction"] == faction
    }


def get_role_count() -> dict:
    return {
        faction: len(get_roles_by_faction(faction))
        for faction in FACTIONS
    }


def get_soya_leader(alive_roles: list[str]):
    """SOYA ichidan hujum huquqiga ega tirik rahbarni topadi."""

    for role_id in SOYA_LEADERS:
        if role_id in alive_roles:
            return role_id

    return None


def validate_roles() -> bool:
    expected = {
        "KRON": 8,
        "SOYA": 7,
        "YAKKA": 4,
    }

    return (
        len(ROLES) == 19
        and get_role_count() == expected
)
  
