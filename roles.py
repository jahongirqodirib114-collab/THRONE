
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
    partner_group: Optional[str] = None


# ==========================================
# FRAKSIYALAR
# ==========================================

FACTIONS = {
    "KRON": "👑",
    "SOYA": "🌑",
    "YAKKA": "⚔️",
}


# ==========================================
# MAXFIY SHERIKLIK GURUHLARI
# ==========================================

PARTNERSHIP_GROUPS = {
    # Shohning maxsus guruhi
    "KING_COMMAND": (
        "king",
        "prince",
        "vizier",
        "commander",
    ),

    # SOYA o'zaro sheriklari
    "SOYA_ALLIANCE": (
        "sauron",
        "angmar",
        "azog",
        "bolg",
        "shadow_watcher",
    ),
}


# ==========================================
# 19 TA ROL
# ==========================================

ROLES = {

    # --------------------------------------
    # KRON — 8 TA ROL
    # --------------------------------------

    "king": Role(
        key="king",
        name="Shoh",
        faction="KRON",
        emoji="👑",
        description=(
            "Har kecha ikkita harakatdan bittasini tanlaydi: "
            "bitta o'yinchini tekshirish yoki o'ldirish. "
            "Bir kechada faqat bitta harakat bajaradi. "
            "Birini tanlagach, ikkinchisi shu kecha yopiladi."
        ),
        actions=("inspect", "kill"),
        partner_group="KING_COMMAND",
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
            "Shoh halok bo'lgandan keyin uning tekshirish "
            "qobiliyatini meros qilib oladi."
        ),
        actions=("inherit_inspection",),
        partner_group="KING_COMMAND",
    ),

    "vizier": Role(
        key="vizier",
        name="Vazir",
        faction="KRON",
        emoji="📜",
        description=(
            "Har kecha Shohga nishon tanlash bo'yicha "
            "maslahat beradi. Yakuniy qarorni Shoh qabul qiladi."
        ),
        actions=("advise_king",),
        partner_group="KING_COMMAND",
    ),

    "commander": Role(
        key="commander",
        name="Bosh qo'mondon",
        faction="KRON",
        emoji="🛡️",
        description=(
            "Har kecha Shohni himoya qiladi. "
            "Himoyasi mutlaq emas va barcha hujumlarni "
            "to'xtata olmaydi."
        ),
        actions=("protect_king",),
        partner_group="KING_COMMAND",
    ),

    "spy": Role(
        key="spy",
        name="Ayg'oqchi",
        faction="KRON",
        emoji="🕵️",
        description=(
            "Tanlangan o'yinchining o'z qobiliyatidan "
            "foydalangan yoki foydalanmaganini aniqlaydi."
        ),
        actions=("check_ability",),
    ),

    "knight": Role(
    key="knight",
    name="Ritsar",
    faction="KRON",
    emoji="⚔️",
    description=(
        "Har kecha butun KRON qirolligini himoya qiladi. "
        "Himoyasi KRON fraksiyasining barcha a'zolariga "
        "taalluqli. Bosh qo'mondondan farqli ravishda "
        "faqat Shohni emas, butun qirollikni himoya qiladi."
    ),
    actions=("protect_kingdom",),
 
),

   "civilian": Role(
        key="civilian",
        name="Tinch aholi",
        faction="KRON",
        emoji="👤",
        description=(
            "Maxsus tungi qobiliyati yo'q. "
            "Kunduzgi muhokama va ovoz berishda qatnashadi."
        ),
    ),

    # --------------------------------------
    # SOYA — 7 TA ROL
    # --------------------------------------

    "sauron": Role(
        key="sauron",
        name="Sauron",
        faction="SOYA",
        emoji="👁️‍🗨️",
        description=(
            "Sauron tirik ekan, SOYA hujumining nishonini "
            "faqat Sauron tanlaydi. Sauron halok bo'lsa, "
            "hujum huquqi navbatdagi tirik rahbarga o'tadi."
        ),
        actions=("shadow_attack",),
        partner_group="SOYA_ALLIANCE",
    ),

    "angmar": Role(
        key="angmar",
        name="Angmar",
        faction="SOYA",
        emoji="🥶",
        description=(
            "Sauron tirikligida SOYA jamoasiga qo'shimcha "
            "ovoz beradi. Sauron halok bo'lsa, hujum huquqini egallaydi."
        ),
        actions=("extra_vote", "shadow_attack"),
        partner_group="SOYA_ALLIANCE",
    ),

    "azog": Role(
        key="azog",
        name="Azog",
        faction="SOYA",
        emoji="👹",
        description=(
            "Sauron tirikligida SOYA jamoasiga qo'shimcha "
            "ovoz beradi. Sauron va Angmar halok bo'lsa, "
            "hujum huquqini egallaydi."
        ),
        actions=("extra_vote", "shadow_attack"),
        partner_group="SOYA_ALLIANCE",
    ),

    "bolg": Role(
        key="bolg",
        name="Bolg",
        faction="SOYA",
        emoji="🪓",
        description=(
            "Sauron tirikligida SOYA jamoasiga qo'shimcha "
            "ovoz beradi. Sauron, Angmar va Azog halok bo'lsa, "
            "hujum huquqini egallaydi."
        ),
        actions=("extra_vote", "shadow_attack"),
        partner_group="SOYA_ALLIANCE",
    ),

    "shadow_watcher": Role(
        key="shadow_watcher",
        name="Soya kuzatuvchisi",
        faction="SOYA",
        emoji="🦇",
        description=(
            "Har kecha bitta o'yinchini tanlaydi. "
            "Tanlangan o'yinchining oldiga kimdir kelgan-kelmaganini "
            "aniqlaydi. Tashrif bo'lsa, tashrif buyurgan shaxsning "
            "kimligini emas, faqat uning rolini biladi. "
            "Natija faqat unga maxfiy yuboriladi."
        ),
        actions=("watch",),
        partner_group="SOYA_ALLIANCE",
    ),

    "false_ambassador": Role(
        key="false_ambassador",
        name="Soxta elchi",
        faction="SOYA",
        emoji="🎭",
        description=(
            "Tekshiruv vaqtida haqiqiy rolini yashiradi "
            "va tekshiruvchiga soxta rol ko'rsatadi."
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
            "hujumga oid izlarni aniqlashni qiyinlashtiradi."
        ),
        actions=("remove_traces",),
    ),

    # --------------------------------------
    # YAKKA — 4 TA ROL
    # --------------------------------------

    "hitman": Role(
        key="hitman",
        name="Yollanma qotil",
        faction="YAKKA",
        emoji="🗡️",
        description=(
            "Har kecha bitta o'yinchini nishonga oladi "
            "va unga suiqasd uyushtiradi. "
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
            "Tanlangan o'yinchining oldiga borib, unga uchta "
            "taom taklif qiladi. Taomlardan biri zaharlangan "
            "bo'lishi mumkin. Oshpaz zaharli taomni tanlamaydi. "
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
            "Tanlangan o'yinchidan 250 Oltin o'g'irlaydi. "
            "O'g'irlangan Oltin O'g'rining hisobiga o'tkaziladi."
        ),
        actions=("steal_gold",),
    ),

    "treasurer": Role(
        key="treasurer",
        name="Xazinachi",
        faction="YAKKA",
        emoji="💰",
        description=(
            "Tanlangan o'yinchidan 250 Oltin soliq yig'adi. "
            "Yig'ilgan Oltin Xazinachining hisobiga o'tkaziladi."
        ),
        actions=("collect_tax",),
    ),
}


# ==========================================
# SOYA HUJUM RAHBARLARI NAVBATI
# ==========================================

SOYA_LEADERS = (
    "sauron",
    "angmar",
    "azog",
    "bolg",
)


# ==========================================
# UMUMIY O'YIN QOIDALARI
# ==========================================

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
    "faction_is_not_partnership": (
        "Bir fraksiyaga tegishli bo'lish barcha rollar "
        "o'zaro sherik ekanini anglatmaydi."
    ),
}


# ==========================================
# ROLNI OLISH
# ==========================================

def get_role(role_key: str) -> Optional[Role]:
    return ROLES.get(role_key)


# ==========================================
# FRAKSIYA ROLLARI
# ==========================================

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


# ==========================================
# SHERIKLARNI ANIQLASH
# ==========================================

def get_partners(role_key: str) -> list[str]:
    role = get_role(role_key)

    if role is None or role.partner_group is None:
        return []

    group = PARTNERSHIP_GROUPS.get(role.partner_group, ())

    return [
        partner
        for partner in group
        if partner != role_key
    ]


def are_partners(role_a: str, role_b: str) -> bool:
    if role_a == role_b:
        return False

    return role_b in get_partners(role_a)


# ==========================================
# SOYA HUJUM RAHBARINI ANIQLASH
# ==========================================

def get_soya_leader(alive_roles: list[str]) -> Optional[str]:
    for leader in SOYA_LEADERS:
        if leader in alive_roles:
            return leader

    return None


# ==========================================
# EMOJILAR
# ==========================================

def get_role_emoji_defaults() -> dict[str, str]:
    return {
        role.key: role.emoji
        for role in ROLES.values()
    }


# ==========================================
# ROL VA SHERIKLIKNI TEKSHIRISH
# ==========================================

def validate_roles() -> bool:
    expected_counts = {
        "KRON": 8,
        "SOYA": 7,
        "YAKKA": 4,
    }

    if len(ROLES) != 19:
        return False

    for faction, expected in expected_counts.items():
        if get_role_count(faction) != expected:
            return False

    for group_name, members in PARTNERSHIP_GROUPS.items():
        for member in members:
            if member not in ROLES:
                return False

            if ROLES[member].partner_group != group_name:
                return False

    return True
