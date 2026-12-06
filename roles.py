
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Role:
    key: str
    name: str
    faction: str
    emoji: str
    description: str
    actions: tuple[str, ...] = ()


FACTIONS = {
    "KRON": "👑",
    "SOYA": "🌑",
    "YAKKA": "⚔️",
}


ROLES = {

    # ==========================================
    # KRON — 8 TA ROL
    # ==========================================

    "king": Role(
        key="king",
        name="Shoh",
        faction="KRON",
        emoji="👑",
        description=(
            "Har kecha ikkita harakatdan bittasini tanlaydi: "
            "bir o'yinchini tekshirish yoki o'ldirish. "
            "Bir kechada faqat bitta harakatni bajaradi. "
            "Bir harakatni tanlagach, ikkinchisi shu kecha yopiladi."
        ),
        actions=("inspect", "kill"),
    ),

    "queen": Role(
        key="queen",
        name="Malika",
        faction="KRON",
        emoji="👸",
        description=(
            "Har kecha bitta o'yinchini tanlaydi va unga "
            "500 Oltin yuboradi."
        ),
        actions=("send_gold",),
    ),

    "prince": Role(
        key="prince",
        name="Shahzoda",
        faction="KRON",
        emoji="🤴",
        description=(
            "Shohning vorisi. Shoh halok bo'lgandan keyin "
            "uning tekshirish qobiliyatini meros qilib oladi."
        ),
        actions=("inherit_inspection",),
    ),

    "vizier": Role(
        key="vizier",
        name="Vazir",
        faction="KRON",
        emoji="📜",
        description=(
            "Har kecha Shohga kimni nishonga olish bo'yicha "
            "maslahat beradi. Yakuniy qarorni Shohning o'zi qabul qiladi."
        ),
        actions=("advise_king",),
    ),

    "commander": Role(
        key="commander",
        name="Bosh qo'mondon",
        faction="KRON",
        emoji="🛡️",
        description=(
            "Har kecha Shohni himoya qiladi. "
            "Uning himoyasi mutlaq emas va barcha hujumlarni "
            "to'xtata olmaydi."
        ),
        actions=("protect_king",),
    ),

    "spy": Role(
        key="spy",
        name="Ayg'oqchi",
        faction="KRON",
        emoji="🕵️",
        description=(
            "Har kecha bitta o'yinchini kuzatadi va "
            "u o'z qobiliyatidan foydalangan yoki foydalanmaganini aniqlaydi."
        ),
        actions=("check_ability",),
    ),

    "knight": Role(
        key="knight",
        name="Ritsar",
        faction="KRON",
        emoji="⚔️",
        description=(
            "KRON fraksiyasiga mansub ritsar. "
            "Maxsus harakatining tafsiloti tasdiqlanmagan."
        ),
    ),

    "civilian": Role(
        key="civilian",
        name="Tinch aholi",
        faction="KRON",
        emoji="👤",
        description=(
            "Maxsus tungi qobiliyatga ega emas. "
            "Kunduzgi muhokama va ovoz berishda qatnashib, "
            "KRON g'alabasi uchun kurashadi."
        ),
    ),

    # ==========================================
    # SOYA — 7 TA ROL
    # ==========================================

    "sauron": Role(
        key="sauron",
        name="Sauron",
        faction="SOYA",
        emoji="👁️‍🗨️",
        description=(
            "Sauron tirik ekan, SOYA hujumining nishonini "
            "faqat Sauron tanlaydi. U halok bo'lsa, "
            "hujum huquqi navbatdagi tirik rahbarga o'tadi."
        ),
        actions=("shadow_attack",),
    ),

    "angmar": Role(
        key="angmar",
        name="Angmar",
        faction="SOYA",
        emoji="🥶",
        description=(
            "Sauron tirikligida SOYA jamoasiga qo'shimcha ovoz beradi. "
            "Sauron halok bo'lsa, hujum huquqini egallaydi."
        ),
        actions=("extra_vote", "shadow_attack"),
    ),

    "azog": Role(
        key="azog",
        name="Azog",
        faction="SOYA",
        emoji="👹",
        description=(
            "Sauron tirikligida SOYA jamoasiga qo'shimcha ovoz beradi. "
            "Sauron va Angmar halok bo'lsa, hujum huquqini egallaydi."
        ),
        actions=("extra_vote", "shadow_attack"),
    ),

    "bolg": Role(
        key="bolg",
        name="Bolg",
        faction="SOYA",
        emoji="🪓",
        description=(
            "Sauron tirikligida SOYA jamoasiga qo'shimcha ovoz beradi. "
            "Sauron, Angmar va Azog halok bo'lsa, "
            "hujum huquqini egallaydi."
        ),
        actions=("extra_vote", "shadow_attack"),
    ),

    "shadow_watcher": Role(
        key="shadow_watcher",
        name="Soya kuzatuvchisi",
        faction="SOYA",
        emoji="🦇",
        description=(
            "Har kecha bitta o'yinchini tanlaydi. "
            "Tanlangan o'yinchining oldiga kimdir kelgan-kelmaganini "
            "biladi. Agar tashrif bo'lgan bo'lsa, tashrif buyurgan "
            "shaxsning kimligini emas, faqat uning rolini aniqlaydi. "
            "Natija faqat Soya kuzatuvchisiga maxfiy yuboriladi."
        ),
        actions=("watch",),
    ),

    "false_ambassador": Role(
        key="false_ambassador",
        name="Soxta elchi",
        faction="SOYA",
        emoji="🎭",
        description=(
            "Tekshiruv vaqtida o'zining haqiqiy rolini yashirib, "
            "tekshiruvchiga soxta rol ko'rsatadi."
        ),
        actions=("false_identity",),
    ),

    "trail_remover": Role(
        key="trail_remover",
        name="Iz yo'qotuvchi",
        faction="SOYA",
        emoji="🌫️",
        description=(
            "SOYA hujumidan keyin hujum izlarini yo'qotadi, "
            "natijada hujumga oid izlarni aniqlash qiyinlashadi."
        ),
        actions=("remove_traces",),
    ),

    # ==========================================
    # YAKKA — 4 TA ROL
    # ==========================================

    "hitman": Role(
        key="hitman",
        name="Yollanma qotil",
        faction="YAKKA",
        emoji="🗡️",
        description=(
            "Har kecha bitta o'yinchini nishonga oladi "
            "va unga suiqasd uyushtiradi. "
            "YAKKA fraksiyasida mustaqil o'ynaydi. "
            "Boshqa YAKKA rollari bilan sherik emas."
        ),
        actions=("attack",),
    ),

    "cook": Role(
        key="cook",
        name="Oshpaz",
        faction="YAKKA",
        emoji="🍲",
        description=(
            "Oshpaz tanlangan o'yinchining oldiga boradi "
            "va unga uchta taom taklif qiladi. "
            "Taomlardan biri zaharlangan bo'lishi mumkin. "
            "Oshpaz qaysi taom zaharlanganini tanlamaydi. "
            "Tanlangan o'yinchi taomlardan birini tanlaydi."
        ),
        actions=("serve_food",),
    ),

    "thief": Role(
        key="thief",
        name="O'g'ri",
        faction="YAKKA",
        emoji="🥷",
        description=(
            "Har kecha bitta o'yinchini tanlab, undan "
            "250 Oltin o'g'irlaydi. O'g'irlangan Oltin "
            "O'g'rining hisobiga o'tkaziladi."
        ),
        actions=("steal_gold",),
    ),

    "treasurer": Role(
        key="treasurer",
        name="Xazinachi",
        faction="YAKKA",
        emoji="💰",
        description=(
            "Har kecha bitta o'yinchini tanlab, undan "
            "250 Oltin soliq yig'adi. Yig'ilgan Oltin "
            "Xazinachining hisobiga o'tkaziladi."
        ),
        actions=("collect_tax",),
    ),
}


# SOYA hujum huquqining ketma-ketligi
SOYA_LEADERS = (
    "sauron",
    "angmar",
    "azog",
    "bolg",
)


GENERAL_RULES = {
    "night_death_reveal": (
        "Tunda halok bo'lgan o'yinchining roli ertalab e'lon qilinadi."
    ),
    "dead_player_actions": (
        "Halok bo'lgan o'yinchi o'yin tugaguncha "
        "harakat va ovoz berishda qatnashmaydi."
    ),
    "yakka_independent": (
        "YAKKA rollari bir-biriga sherik emas. "
        "Har biri mustaqil o'ynaydi."
    ),
}


def get_role(role_key: str) -> Optional[Role]:
    return ROLES.get(role_key)


def get_roles_by_faction(faction: str) -> list[Role]:
    faction = faction.upper()
    return [
        role
        for role in ROLES.values()
        if role.faction == faction
    ]


def get_role_count(faction: Optional[str] = None) -> int:
    if faction is None:
        return len(ROLES)

    return len(get_roles_by_faction(faction))


def get_soya_leader(alive_roles: list[str]) -> Optional[str]:
    for leader in SOYA_LEADERS:
        if leader in alive_roles:
            return leader

    return None


def get_role_emoji_defaults() -> dict[str, str]:
    return {
        role.key: role.emoji
        for role in ROLES.values()
    }


def validate_roles() -> bool:
    expected = {
        "KRON": 8,
        "SOYA": 7,
        "YAKKA": 4,
    }

    if len(ROLES) != 19:
        return False

    for faction, count in expected.items():
        if get_role_count(faction) != count:
            return False

    return True
