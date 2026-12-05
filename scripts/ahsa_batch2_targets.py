# -*- coding: utf-8 -*-
"""RSCA-10 Ahsa batch 2 targets: waterproof / thermal insulation (non-acoustic)."""

CITY_AR = "الأحساء"
CITY_EN = "ahsa"
PHONE_DISPLAY = "0552481093"
PHONE_E164 = "+966552481093"
PHONE_WA = "966552481093"

CATEGORY_SERVICES = 2457  # الخدمات
CATEGORY_LEAK_INSUL = 2778  # خدمات كشف التسربات والعزل
CATEGORY_ROOF = 2681  # عزل أسطح
CATEGORY_TANK = 2682  # عزل خزانات
CATEGORY_BATH = 2683  # عزل حمامات
CATEGORY_THERMAL = 2685  # عزل حراري
CATEGORY_WATER = 2686  # عزل مائي
CATEGORY_INSUL = 2833  # عزل
CATEGORY_POOL_SVCS = 2364  # خدمات المسابح

# Published Ahsa URLs only (safe internal links)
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

# Featured media from insulation / waterproof library
MEDIA = {
    "roof_a": 11079,
    "roof_b": 11078,
    "roof_c": 11077,
    "roof_d": 11076,
    "roof_e": 11075,
    "roof_f": 11074,
    "roof_g": 11073,
    "roof_h": 11072,
    "roof_j": 11071,
    "waterproof": 2879,
    "fabric": 2602,
    "temp": 2612,
    "wall": 2610,
    "tank": 2689,
    "pool": 2896,
    "bath": 2784,
}

# Full batch-2 service list (include existing roof insulation for audit skip)
AUDIT_SERVICES = [
    {
        "service": "عزل أسطح",
        "title": "شركة عزل الأسطح بالأحساء",
        "focus": "عزل أسطح في الأحساء",
        "slug": "roof-insulation-ahsa",
        "key": "roof_general",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_ROOF],
    },
    {
        "service": "عزل أسطح مائي",
        "title": "عزل أسطح مائي في الأحساء",
        "focus": "عزل أسطح مائي في الأحساء",
        "slug": "waterproof-roof-insulation-ahsa",
        "key": "roof_water",
        "media": "roof_a",
        "emoji": "🛡️",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_ROOF, CATEGORY_WATER],
        "angle": "حماية بلاطة السطح من تسرب الأمطار وركود المياه قبل وصول الرطوبة للشقق السفلية",
    },
    {
        "service": "عزل أسطح حراري",
        "title": "عزل أسطح حراري في الأحساء",
        "focus": "عزل أسطح حراري في الأحساء",
        "slug": "thermal-roof-insulation-ahsa",
        "key": "roof_thermal",
        "media": "temp",
        "emoji": "☀️",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_ROOF, CATEGORY_THERMAL],
        "angle": "خفض انتقال حرارة السطح إلى الأدوار العلوية وتقليل ضغط التكييف صيفاً",
    },
    {
        "service": "عزل فوم",
        "title": "عزل فوم في الأحساء",
        "focus": "عزل فوم في الأحساء",
        "slug": "foam-insulation-ahsa",
        "key": "foam",
        "media": "roof_b",
        "emoji": "🧴",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_INSUL, CATEGORY_ROOF],
        "angle": "رش فوم بولي يوريثان يغلق المسامات ويوحد طبقة العزل على الأسطح غير المنتظمة",
    },
    {
        "service": "عزل شينكو",
        "title": "عزل شينكو في الأحساء",
        "focus": "عزل شينكو في الأحساء",
        "slug": "shinko-insulation-ahsa",
        "key": "shinko",
        "media": "roof_c",
        "emoji": "🏗️",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_ROOF],
        "angle": "معالجة صفائح الشينكو من التسرب والضوضاء الحرارية عند الوصلات والمرازي",
    },
    {
        "service": "عزل خزانات المياه",
        "title": "عزل خزانات المياه في الأحساء",
        "focus": "عزل خزانات المياه في الأحساء",
        "slug": "water-tank-insulation-ahsa",
        "key": "tank",
        "media": "tank",
        "emoji": "🛢️",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_TANK, CATEGORY_WATER],
        "angle": "عزل جسم الخزان وقاعدته من الداخل أو الخارج لحماية المياه ومنع تسرب القاعدة",
    },
    {
        "service": "عزل حمامات",
        "title": "عزل حمامات في الأحساء",
        "focus": "عزل حمامات في الأحساء",
        "slug": "bathroom-waterproofing-ahsa",
        "key": "bathroom",
        "media": "bath",
        "emoji": "🚿",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_BATH, CATEGORY_WATER],
        "angle": "عزل أرضية وجدران الحمام قبل البلاط لمنع تسرب الاستحمام إلى الشقق أو الأسقف السفلية",
    },
    {
        "service": "عزل مسابح",
        "title": "عزل مسابح في الأحساء",
        "focus": "عزل مسابح في الأحساء",
        "slug": "pool-waterproofing-ahsa",
        "key": "pool",
        "media": "pool",
        "emoji": "🏊",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_WATER, CATEGORY_POOL_SVCS],
        "angle": "عزل جسم المسبح وفواصل التمدد قبل التشطيب النهائي لتقليل فقد الماء وهبوط الضغط",
    },
    {
        "service": "عزل بدرومات",
        "title": "عزل بدرومات في الأحساء",
        "focus": "عزل بدرومات في الأحساء",
        "slug": "basement-waterproofing-ahsa",
        "key": "basement",
        "media": "wall",
        "emoji": "🧱",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_WATER],
        "angle": "صد رطوبة التربة والمياه الجوفية عن جدران وأرضية البدروم قبل تلف التشطيب",
    },
    {
        "service": "عزل مائي للمباني",
        "title": "عزل مائي للمباني في الأحساء",
        "focus": "عزل مائي للمباني في الأحساء",
        "slug": "building-waterproofing-ahsa",
        "key": "building_water",
        "media": "waterproof",
        "emoji": "🏢",
        "categories": [CATEGORY_SERVICES, CATEGORY_LEAK_INSUL, CATEGORY_WATER],
        "angle": "نظام عزل مائي متكامل للواجهات والأسطح ونقاط الاختراق في المباني السكنية والتجارية",
    },
]

CREATE_TARGETS = [t for t in AUDIT_SERVICES if t["key"] != "roof_general"]
