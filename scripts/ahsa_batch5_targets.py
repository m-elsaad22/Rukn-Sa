# -*- coding: utf-8 -*-
"""RSCA-13 Ahsa batch 5 targets: AC / cooling."""

CITY_AR = "الأحساء"
PHONE_DISPLAY = "0552481093"
PHONE_E164 = "+966552481093"
PHONE_WA = "966552481093"

CATEGORY_SERVICES = 2457
CATEGORY_MAINT = 2590  # خدمات الصيانة
CATEGORY_CLEANING = 251  # خدمات التنظيف
CATEGORY_AC_WASH = 3667  # غسيل وتنظيف المكيفات
CATEGORY_SPLIT = 2660  # صيانة مكيفات سبليت
CATEGORY_CENTRAL = 2659  # صيانة تكييف مركزي

INTERNAL_LINKS = {
    "services": "https://www.rukn-eltatawer.com/sa/services/",
    "ahsa_city": "https://www.rukn-eltatawer.com/sa/cities/ahsa/",
    "contact": "https://www.rukn-eltatawer.com/sa/contact-us/",
    "ac_wash": "https://www.rukn-eltatawer.com/sa/ac-cleaning-washing-ahsa/",
    "leak_primary": "https://www.rukn-eltatawer.com/sa/water-leak-detection-al-ahsa/",
}

MEDIA = {
    "clean": 2897,
    "temp": 2612,
    "tools": 2786,
    "repair": 2629,
    "equip": 2600,
    "toolbox": 2733,
    "elec": 2690,
    "pipe": 2812,
    "clean2": 2895,
    "net": 2894,
    "plumb": 2869,
}

AUDIT_SERVICES = [
    {
        "service": "صيانة مكيفات",
        "title": "صيانة مكيفات في الأحساء",
        "focus": "صيانة مكيفات في الأحساء",
        "slug": "ac-maintenance-ahsa",
        "key": "ac_maint",
        "media": "tools",
        "emoji": "❄️",
        "categories": [CATEGORY_SERVICES, CATEGORY_MAINT],
        "angle": "صيانة دورية وطارئة للمكيفات المنزلية قبل ذروة الحر مع فحص تبريد وضغط وتشغيل",
    },
    {
        "service": "تنظيف وغسيل مكيفات",
        "title": "شركة غسيل وتنظيف المكيفات بالأحساء",
        "focus": "غسيل وتنظيف المكيفات في الأحساء",
        "slug": "ac-cleaning-washing-ahsa",
        "key": "ac_wash",
        "categories": [CATEGORY_SERVICES, CATEGORY_CLEANING, CATEGORY_MAINT, CATEGORY_AC_WASH],
        "angle": "existing",
    },
    {
        "service": "تركيب مكيفات",
        "title": "تركيب مكيفات في الأحساء",
        "focus": "تركيب مكيفات في الأحساء",
        "slug": "ac-installation-ahsa",
        "key": "ac_install",
        "media": "equip",
        "emoji": "🛠️",
        "categories": [CATEGORY_SERVICES, CATEGORY_MAINT],
        "angle": "تركيب مكيف جديد بموقع وتفريغ وسحب صحيحين ليناسب حمل الغرفة وحر الأحساء",
    },
    {
        "service": "فك وتركيب مكيفات",
        "title": "فك وتركيب مكيفات في الأحساء",
        "focus": "فك وتركيب مكيفات في الأحساء",
        "slug": "ac-removal-installation-ahsa",
        "key": "ac_move",
        "media": "toolbox",
        "emoji": "📦",
        "categories": [CATEGORY_SERVICES, CATEGORY_MAINT],
        "angle": "فك مكيف قائم وإعادة تركيبه في موقع جديد مع حفظ الفريون وتجنب تلف المواسير",
    },
    {
        "service": "تعبئة فريون",
        "title": "تعبئة فريون في الأحساء",
        "focus": "تعبئة فريون في الأحساء",
        "slug": "ac-freon-refill-ahsa",
        "key": "freon",
        "media": "temp",
        "emoji": "🧊",
        "categories": [CATEGORY_SERVICES, CATEGORY_MAINT],
        "angle": "فحص تسرب ثم تعبئة فريون بالنوع والكمية المناسبة لا تعبئة عشوائية فوق نقص مزمن",
    },
    {
        "service": "إصلاح مكيفات",
        "title": "إصلاح مكيفات في الأحساء",
        "focus": "إصلاح مكيفات في الأحساء",
        "slug": "ac-repair-ahsa",
        "key": "ac_repair",
        "media": "repair",
        "emoji": "🔧",
        "categories": [CATEGORY_SERVICES, CATEGORY_MAINT],
        "angle": "تشخيص عطل التبريد أو التشغيل وإصلاح القطعة المعطوبة بدل استبدال مبكر غير لازم",
    },
    {
        "service": "صيانة سبليت",
        "title": "صيانة سبليت في الأحساء",
        "focus": "صيانة سبليت في الأحساء",
        "slug": "split-ac-maintenance-ahsa",
        "key": "split",
        "media": "clean",
        "emoji": "🏠",
        "categories": [CATEGORY_SERVICES, CATEGORY_MAINT, CATEGORY_SPLIT],
        "angle": "صيانة وحدات السبليت الداخلية والخارجية: فلاتر، مبادلات، درين، وضغط تشغيل",
    },
    {
        "service": "شباك",
        "title": "مكيفات شباك في الأحساء",
        "focus": "مكيفات شباك في الأحساء",
        "slug": "window-ac-ahsa",
        "key": "window",
        "media": "elec",
        "emoji": "🪟",
        "categories": [CATEGORY_SERVICES, CATEGORY_MAINT],
        "angle": "خدمة مكيف الشباك من تثبيت وعطل تبريد وضوضاء بما يناسب الفتحة والجهد الكهربائي",
    },
    {
        "service": "مركزية",
        "title": "مكيفات مركزية في الأحساء",
        "focus": "مكيفات مركزية في الأحساء",
        "slug": "central-ac-ahsa",
        "key": "central",
        "media": "pipe",
        "emoji": "🏢",
        "categories": [CATEGORY_SERVICES, CATEGORY_MAINT, CATEGORY_CENTRAL],
        "angle": "صيانة وتشغيل التكييف المركزي: وحدة خارجية ومجاري وتوزيع هواء للمنزل أو المبنى",
    },
    {
        "service": "تأسيس وتمديدات التكييف",
        "title": "تأسيس وتمديدات التكييف في الأحساء",
        "focus": "تأسيس وتمديدات التكييف في الأحساء",
        "slug": "ac-ducting-installation-ahsa",
        "key": "ducting",
        "media": "plumb",
        "emoji": "📐",
        "categories": [CATEGORY_SERVICES, CATEGORY_MAINT],
        "angle": "تأسيس مواسير النحاس والدرين والكهرباء والمجاري قبل التشطيب النهائي",
    },
    {
        "service": "تنظيف مجاري الهواء",
        "title": "تنظيف مجاري الهواء في الأحساء",
        "focus": "تنظيف مجاري الهواء في الأحساء",
        "slug": "air-duct-cleaning-ahsa",
        "key": "duct_clean",
        "media": "net",
        "emoji": "🌬️",
        "categories": [CATEGORY_SERVICES, CATEGORY_CLEANING, CATEGORY_MAINT, CATEGORY_CENTRAL],
        "angle": "تنظيف مجاري وقنوات الهواء من الغبار والرواسب لتحسين تدفق الهواء وجودته",
    },
]

CREATE_TARGETS = [t for t in AUDIT_SERVICES if t["key"] != "ac_wash"]
