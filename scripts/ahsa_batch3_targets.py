# -*- coding: utf-8 -*-
"""RSCA-11 Ahsa batch 3 targets: sound insulation / noise treatment."""

CITY_AR = "الأحساء"
CITY_EN = "ahsa"
PHONE_DISPLAY = "0552481093"
PHONE_E164 = "+966552481093"
PHONE_WA = "966552481093"

CATEGORY_SERVICES = 2457  # الخدمات
CATEGORY_LEAK_INSUL = 2778  # خدمات كشف التسربات والعزل
CATEGORY_SOUND = 2687  # عزل صوتي
CATEGORY_INSUL = 2833  # عزل

INTERNAL_LINKS = {
    "services": "https://www.rukn-eltatawer.com/sa/services/",
    "cities": "https://www.rukn-eltatawer.com/sa/cities/",
    "ahsa_city": "https://www.rukn-eltatawer.com/sa/cities/ahsa/",
    "contact": "https://www.rukn-eltatawer.com/sa/contact-us/",
    "about": "https://www.rukn-eltatawer.com/sa/about/",
    "roof_insul": "https://www.rukn-eltatawer.com/sa/roof-insulation-ahsa/",
    "leak_primary": "https://www.rukn-eltatawer.com/sa/water-leak-detection-al-ahsa/",
    "home_cleaning": "https://www.rukn-eltatawer.com/sa/home-cleaning-ahsa/",
    "ac_cleaning": "https://www.rukn-eltatawer.com/sa/ac-cleaning-washing-ahsa/",
    "pest": "https://www.rukn-eltatawer.com/sa/pest-control-ahsa/",
}

# Featured media (no dedicated acoustic library; reuse related building/insulation assets)
MEDIA = {
    "wall": 2610,
    "floor": 2609,
    "temp": 2612,
    "equip": 2600,
    "toolbox": 2733,
    "studio": 2881,
    "roof_a": 11079,
    "roof_b": 11078,
    "roof_c": 11077,
    "roof_d": 11076,
    "roof_e": 11075,
    "roof_f": 11074,
    "roof_g": 11073,
}

AUDIT_SERVICES = [
    {
        "service": "عزل صوت",
        "title": "عزل صوت في الأحساء",
        "focus": "عزل صوت في الأحساء",
        "slug": "soundproofing-ahsa",
        "key": "general_sound",
        "media": "roof_a",
        "emoji": "🔇",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_SOUND],
        "angle": "تشخيص مصدر الضوضاء ومسار انتقاله ثم اختيار حل عزل يناسب نوع الصوت والمبنى",
    },
    {
        "service": "عزل صوت الجدران",
        "title": "عزل صوت الجدران في الأحساء",
        "focus": "عزل صوت الجدران في الأحساء",
        "slug": "wall-soundproofing-ahsa",
        "key": "walls",
        "media": "wall",
        "emoji": "🧱",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_SOUND],
        "angle": "إضعاف انتقال الصوت عبر الجدران الفاصلة بين الغرف أو الوحدات المتجاورة",
    },
    {
        "service": "عزل صوت الغرف",
        "title": "عزل صوت الغرف في الأحساء",
        "focus": "عزل صوت الغرف في الأحساء",
        "slug": "room-soundproofing-ahsa",
        "key": "rooms",
        "media": "roof_b",
        "emoji": "🚪",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_SOUND],
        "angle": "عزل غرفة محددة كغرفة نوم أو مكتب منزلي من ضوضاء باقي المنزل أو الجوار",
    },
    {
        "service": "عزل صوت الأسقف",
        "title": "عزل صوت الأسقف في الأحساء",
        "focus": "عزل صوت الأسقف في الأحساء",
        "slug": "ceiling-soundproofing-ahsa",
        "key": "ceilings",
        "media": "roof_c",
        "emoji": "⬆️",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_SOUND],
        "angle": "تقليل صوت الخطوات والارتطام القادم من الطابق العلوي عبر السقف",
    },
    {
        "service": "عزل صوت الأرضيات",
        "title": "عزل صوت الأرضيات في الأحساء",
        "focus": "عزل صوت الأرضيات في الأحساء",
        "slug": "floor-soundproofing-ahsa",
        "key": "floors",
        "media": "floor",
        "emoji": "⬇️",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_SOUND],
        "angle": "تثبيت طبقات عزل تحت الأرضية لتقليل صوت الصدم والخطوات نحو الأسفل أو الغرف المجاورة",
    },
    {
        "service": "عزل صوت النوافذ والأبواب",
        "title": "عزل صوت النوافذ والأبواب في الأحساء",
        "focus": "عزل صوت النوافذ والأبواب في الأحساء",
        "slug": "window-door-soundproofing-ahsa",
        "key": "openings",
        "media": "roof_d",
        "emoji": "🪟",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_SOUND],
        "angle": "سد مسارات الصوت عبر الفتحات: إحكام الإطارات والزجاج والأبواب دون خلط خدمات أخرى",
    },
    {
        "service": "عزل صوت الشقق",
        "title": "عزل صوت الشقق في الأحساء",
        "focus": "عزل صوت الشقق في الأحساء",
        "slug": "apartment-soundproofing-ahsa",
        "key": "apartments",
        "media": "roof_e",
        "emoji": "🏢",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_SOUND],
        "angle": "حلول عملية لشقق متلاصقة حيث يصل صوت الجيران عبر الجدران والأسقف والممرات المشتركة",
    },
    {
        "service": "عزل صوت الاستوديوهات",
        "title": "عزل صوت الاستوديوهات في الأحساء",
        "focus": "عزل صوت الاستوديوهات في الأحساء",
        "slug": "studio-soundproofing-ahsa",
        "key": "studios",
        "media": "studio",
        "emoji": "🎙️",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_SOUND],
        "angle": "بناء بيئة تسجيل أو بث بخفض تسرب الصوت للخارج والانعكاسات الداخلية المزعجة",
    },
    {
        "service": "عزل غرف المولدات",
        "title": "عزل غرف المولدات في الأحساء",
        "focus": "عزل غرف المولدات في الأحساء",
        "slug": "generator-room-soundproofing-ahsa",
        "key": "generators",
        "media": "toolbox",
        "emoji": "⚙️",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_SOUND],
        "angle": "احتواء ضوضاء المولد والاهتزاز داخل غرفة المعدات قبل أن تنتقل للوحدات السكنية",
    },
    {
        "service": "تركيب ألواح عزل الصوت",
        "title": "تركيب ألواح عزل الصوت في الأحساء",
        "focus": "تركيب ألواح عزل الصوت في الأحساء",
        "slug": "soundproofing-panels-installation-ahsa",
        "key": "panels",
        "media": "roof_f",
        "emoji": "📐",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_SOUND],
        "angle": "تركيب ألواح صوتية بالمواضع والكثافة المناسبة حسب هدف الامتصاص أو العزل",
    },
    {
        "service": "معالجة الضوضاء الخارجية",
        "title": "معالجة الضوضاء الخارجية في الأحساء",
        "focus": "معالجة الضوضاء الخارجية في الأحساء",
        "slug": "external-noise-treatment-ahsa",
        "key": "external",
        "media": "temp",
        "emoji": "🚗",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_SOUND],
        "angle": "خفض دخول ضوضاء الشارع والجوار عبر الغلاف الخارجي للمبنى والنوافذ والفتحات",
    },
]

CREATE_TARGETS = list(AUDIT_SERVICES)
