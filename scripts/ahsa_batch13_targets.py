# -*- coding: utf-8 -*-
"""RSCA-21 Ahsa batch 13 targets: home appliances (7)."""

CITY_AR = "الأحساء"
PHONE_DISPLAY = "0552481093"
PHONE_E164 = "+966552481093"
PHONE_WA = "966552481093"

CATEGORY_SERVICES = 2457
CATEGORY_HOME_APPLIANCES = 2342
CATEGORY_MAINT_PARENT = 2590
CATEGORY_APPLIANCE_ELEC = 2667
CATEGORY_OVEN = 2665
CITY_TERM_AHSA = 3591

INTERNAL_LINKS = {
    "services": "https://www.rukn-eltatawer.com/sa/services/",
    "ahsa_city": "https://www.rukn-eltatawer.com/sa/cities/ahsa/",
    "contact": "https://www.rukn-eltatawer.com/sa/contact-us/",
    "home_cleaning": "https://www.rukn-eltatawer.com/sa/home-cleaning-ahsa/",
}

MEDIA = {
    "c1": 2897,
    "c2": 2895,
    "c3": 2894,
    "c4": 2896,
    "repair": 2629,
    "tools": 2786,
    "toolbox": 2733,
    "equip": 2600,
    "temp": 2612,
    "wall": 2610,
}

A = [CATEGORY_SERVICES, CATEGORY_HOME_APPLIANCES, CATEGORY_MAINT_PARENT, CATEGORY_APPLIANCE_ELEC]
O = [CATEGORY_SERVICES, CATEGORY_HOME_APPLIANCES, CATEGORY_MAINT_PARENT, CATEGORY_OVEN]


def T(service, title, slug, key, media, emoji, cats, angle):
    return {
        "service": service,
        "title": title,
        "focus": title,
        "slug": slug,
        "key": key,
        "media": media,
        "emoji": emoji,
        "categories": cats,
        "cities": [CITY_TERM_AHSA],
        "angle": angle,
    }


CREATE_TARGETS = [
    T(
        "صيانة الأجهزة الكهربائية",
        "صيانة الأجهزة الكهربائية في الأحساء",
        "appliance-maintenance-ahsa",
        "appliance",
        "equip",
        "🔌",
        A,
        "تشخيص أعطال الأجهزة الكهربائية المنزلية ثم قطع الغيار وزيارة الفني",
    ),
    T(
        "صيانة غسالات",
        "صيانة غسالات في الأحساء",
        "washer-maintenance-ahsa",
        "washer",
        "tools",
        "🧺",
        A,
        "صيانة غسالات من عرض الدوران والتصريف إلى قطع الغيار وزيارة الفني",
    ),
    T(
        "صيانة ثلاجات",
        "صيانة ثلاجات في الأحساء",
        "fridge-maintenance-ahsa",
        "fridge",
        "temp",
        "❄️",
        A,
        "صيانة ثلاجات من ضعف التبريد والصقيع إلى التشخيص وقطع الغيار",
    ),
    T(
        "صيانة ميكروويف",
        "صيانة ميكروويف في الأحساء",
        "microwave-maintenance-ahsa",
        "microwave",
        "toolbox",
        "📡",
        A,
        "صيانة ميكروويف لأمان الباب والتسخين قبل أي فتح للوحدة",
    ),
    T(
        "صيانة أفران",
        "صيانة أفران في الأحساء",
        "oven-maintenance-ahsa",
        "oven",
        "repair",
        "🔥",
        O,
        "صيانة أفران كهربائية أو غاز للتسخين غير المنتظم والثرموستات",
    ),
    T(
        "صيانة بوتاجازات",
        "صيانة بوتاجازات في الأحساء",
        "stove-maintenance-ahsa",
        "stove",
        "c1",
        "🍳",
        A,
        "صيانة بوتاجازات لشعلات الغاز والإشعال مع فحص تسرب آمن",
    ),
    T(
        "صيانة نشافات",
        "صيانة نشافات في الأحساء",
        "dryer-maintenance-ahsa",
        "dryer",
        "c2",
        "🌀",
        A,
        "صيانة نشافات من ضعف التجفيف وفلاتر الوبر إلى قطع الغيار",
    ),
]

AUDIT_SERVICES = CREATE_TARGETS
