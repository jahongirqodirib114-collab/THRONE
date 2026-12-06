
"""
THRONE — 19 ta rol

KRON: 8
SOYA: 7
YAKKA: 4

Mexanika holatlari:
confirmed — tasdiqlangan qoida
historical — eski suhbatda qayd etilgan, yakuniyligi noaniq
"""

FACTIONS = {
    "KRON": {"name": "KRON", "emoji_key": "faction.kron"},
    "SOYA": {"name": "SOYA", "emoji_key": "faction.soya"},
    "YAKKA": {"name": "YAKKA", "emoji_key": "faction.yakka"},
}


ROLES = {

    # =============== KRON — 8 ===============

    "king": {
        "name": "Shoh",
        "faction": "KRON",
        "emoji_key": "role.king",
        "description": (
            "Har kecha bitta o‘yinchini tekshirish yoki "
            "bitta o‘yinchini o‘ldirishdan birini tanlaydi. "
            "Bir kechada faqat bitta harakat bajaradi. "
            "Birini tanlagach, ikkinchisi yopiladi."
        ),
        "mechanics_status": "confirmed",
        "actions": ["inspect", "kill"],
    },

    "prince": {
        "name": "Shahzoda",
        "faction": "KRON",
        "emoji_key": "role.prince",
        "description": (
            "Shohning vorisi. Shoh halok bo‘lsa, Shahzoda "
            "uning o‘rnini egallaydi va Shohning tekshirish "
            "qobiliyatini meros oladi."
        ),
        "mechanics_status": "confirmed",
        "actions": ["inherit_king_inspection"],
    },

    "vizier": {
        "name": "Vazir",
        "faction": "KRON",
        "emoji_key": "role.vizier",
        "description": (
            "Har ikki kechada bir marta KRON a'zosini "
            "tekshirishi haqidagi mexanika eski suhbatda qayd etilgan."
        ),
        "mechanics_status": "historical",
        "actions": ["inspect_kron"],
        "cooldown_nights": 2,
    },

    "commander": {
        "name": "Bosh qo‘mondon",
        "faction": "KRON",
        "emoji_key": "role.commander",
        "description": (
            "Tunda Shohni himoya qiladi. Himoyasi mutlaq emas, "
            "barcha hujumlarni to‘xtata olmaydi."
        ),
        "mechanics_status": "confirmed",
        "actions": ["protect_king"],
    },

    "queen": {
        "name": "Malika",
        "faction": "KRON",
        "emoji_key": "role.queen",
        "description": (
            "Har kecha bitta o‘yinchiga 500 Oltin yuboradi."
        ),
        "mechanics_status": "historical",
        "actions": ["send_gold"],
        "gold_amount": 500,
    },

    "spy": {
        "name": "Ayg‘oqchi",
        "faction": "KRON",
        "emoji_key": "role.spy",
        "description": (
            "Tanlangan o‘yinchi o‘z qobiliyatidan foydalanganmi "
            "yoki yo‘qmi, shuni aniqlaydi."
        ),
        "mechanics_status": "historical",
        "actions": ["check_ability_usage"],
    },

    "knight": {
        "name": "Ritsar",
        "faction": "KRON",
        "emoji_key": "role.knight",
        "description": (
            "Bir hujumdan bir marta omon qolishi haqidagi "
            "mexanika eski suhbatda qayd etilgan."
        ),
        "mechanics_status": "historical",
        "actions": ["survive_one_attack"],
        "survival_uses": 1,
    },

    "civilian": {
        "name": "Tinch aholi",
        "faction": "KRON",
        "emoji_key": "role.civilian",
        "description": (
            "Kunduzgi muhokama va ovoz berishda qatnashadi. "
            "Tunda maxsus harakat bajarmaydi."
        ),
        "mechanics_status": "confirmed",
        "actions": [],
    },


    # =============== SOYA — 7 ===============

    "sauron": {
        "name": "Sauron",
        "faction": "SOYA",
        "emoji_key": "role.sauron",
        "description": (
            "Tirik bo‘lsa, SOYA hujumi uchun nishonni "
            "faqat Sauron tanlaydi."
        ),
        "mechanics_status": "confirmed",
        "actions": ["choose_shadow_target"],
        "attack_priority": 1,
    },

    "angmar": {
        "name": "Angmar",
        "faction": "SOYA",
        "emoji_key": "role.angmar",
        "description": (
            "Sauron tirikligida qo‘shimcha ovoz beradi. "
            "Sauron halok bo‘lsa, hujum huquqi Angmarga o‘tadi."
        ),
        "mechanics_status": "confirmed",
        "actions": ["shadow_extra_vote", "lead_shadow_attack"],
        "attack_priority": 2,
    },

    "azog": {
        "name": "Azog",
        "faction": "SOYA",
        "emoji_key": "role.azog",
        "description": (
            "Sauron tirikligida qo‘shimcha ovoz beradi. "
            "Angmar ham halok bo‘lsa, hujum huquqi Azogga o‘tadi."
        ),
        "mechanics_status": "confirmed",
        "actions": ["shadow_extra_vote", "lead_shadow_attack"],
        "attack_priority": 3,
    },

    "bolg": {
        "name": "Bolg",
        "faction": "SOYA",
        "emoji_key": "role.bolg",
        "description": (
            "Sauron tirikligida qo‘shimcha ovoz beradi. "
            "Sauron, Angmar va Azog halok bo‘lsa, "
            "hujum huquqi Bolgga o‘tadi."
        ),
        "mechanics_status": "confirmed",
        "actions": ["shadow_extra_vote", "lead_shadow_attack"],
        "attack_priority": 4,
    },

    "shadow_watcher": {
        "name": "Soya kuzatuvchisi",
        "faction": "SOYA",
        "emoji_key": "role.shadow_watcher",
        "description": (
            "Har kecha bitta o‘yinchini tanlaydi. "
            "Uning oldiga kimdir kelgan-kelmaganini biladi. "
            "Tashrif bo‘lsa, tashrif buyurgan shaxsning "
            "kimligini emas, faqat rolini aniqlaydi. "
            "Natija faqat unga maxfiy yuboriladi."
        ),
        "mechanics_status": "confirmed",
        "actions": ["observe_visitors"],
    },

    "false_ambassador": {
        "name": "Soxta elchi",
        "faction": "SOYA",
        "emoji_key": "role.false_ambassador",
        "description": (
            "Tekshiruv vaqtida o‘zining haqiqiy rolini emas, "
            "soxta rolini ko‘rsatadi."
        ),
        "mechanics_status": "confirmed",
        "actions": ["hide_true_role"],
    },

    "trail_remover": {
        "name": "Iz yo‘qotuvchi",
        "faction": "SOYA",
        "emoji_key": "role.trail_remover",
        "description": (
            "SOYA hujumidan keyin hujum izini yashiradi."
        ),
        "mechanics_status": "historical",
        "actions": ["hide_attack_trail"],
    },


    # =============== YAKKA — 4 ===============

    "hitman": {
        "name": "Yollanma qotil",
        "faction": "YAKKA",
        "emoji_key": "role.hitman",
        "description": (
            "Har kecha bitta o‘yinchiga hujum qiladi. "
            "Agar nishon himoyalanmagan bo‘lsa, halok bo‘ladi."
        ),
        "mechanics_status": "historical",
        "actions": ["attack"],
    },

    "cook": {
        "name": "Oshpaz",
        "faction": "YAKKA",
        "emoji_key": "role.cook",
        "description": (
            "Tanlangan o‘yinchiga uchta taom taklif qiladi. "
            "Ulardan biri zaharlangan bo‘ladi. "
            "Oshpaz qaysi taom zaharli ekanini bilmaydi "
            "va tanlamaydi. Taomlardan birini mehmon tanlaydi. "
            "Zahar keyingi tong ta'sir qilishi haqidagi qoida "
            "ham eski suhbatda muhokama qilingan."
        ),
        "mechanics_status": "historical",
        "actions": ["serve_three_dishes"],
        "dish_count": 3,
    },

    "thief": {
        "name": "O‘g‘ri",
        "faction": "YAKKA",
        "emoji_key": "role.thief",
        "description": (
            "Har kecha bitta o‘yinchidan 250 Oltin o‘g‘irlaydi. "
            "Nishonda yetarli Oltin bo‘lmasa, o‘g‘irlik amalga oshmaydi."
        ),
        "mechanics_status": "historical",
        "actions": ["steal_gold"],
        "gold_amount": 250,
    },

    "treasurer": {
        "name": "Xazinachi",
        "faction": "YAKKA",
        "emoji_key": "role.treasurer",
        "description": (
            "Har kecha bitta o‘yinchidan 250 Oltin soliq yig‘adi."
        ),
        "mechanics_status": "historical",
        "actions": ["collect_tax"],
        "gold_amount": 250,
    },
}


# SOYA HUJUMI USTUVORLIGI
SOYA_LEADERS = [
    "sauron",
    "angmar",
    "azog",
    "bolg",
]


SOYA_ATTACK_RULES = {
    "sauron_alive": (
        "Sauron tirik bo‘lsa, nishonni faqat Sauron tanlaydi. "
        "Angmar, Azog va Bolg qo‘shimcha ovoz beradi."
    ),
    "leader_order": SOYA_LEADERS,
    "transfer_rule": (
        "Sauron halok bo‘lsa, hujum huquqi Angmar, "
        "Azog va Bolg tartibida keyingi tirik rahbarga o‘tadi."
    ),
}


GENERAL_RULES = {
    "night_death_role_reveal": (
        "Tunda halok bo‘lgan o‘yinchining roli ertalab e'lon qilinadi."
    ),
    "dead_player_actions": (
        "Halok bo‘lgan o‘yinchi o‘yin tugaguncha "
        "harakat va ovoz berishda qatnashmaydi."
    ),
}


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
    for role_id in SOYA_LEADERS:
        if role_id in alive_roles:
            return role_id
    return None


def validate_roles() -> bool:
    return (
        len(ROLES) == 19
        and get_role_count() == {
            "KRON": 8,
            "SOYA": 7,
            "YAKKA": 4,
        }
    )
    
