# -*- coding: utf-8 -*-
"""RSCA-14 Ahsa batch 6 targets: specialized cleaning."""

CITY_AR = "الأحساء"
PHONE_DISPLAY = "0552481093"
PHONE_E164 = "+966552481093"
PHONE_WA = "966552481093"

CATEGORY_SERVICES = 2457
CATEGORY_CLEANING = 251
CATEGORY_HOUSE = 2754
CATEGORY_VILLA = 2755
CATEGORY_APT = 2756
CATEGORY_CARPET = 3665
CATEGORY_TANK = 2654
CATEGORY_MARBLE = 3671

INTERNAL_LINKS = {
    "services": "https://www.rukn-eltatawer.com/sa/services/",
    "ahsa_city": "https://www.rukn-eltatawer.com/sa/cities/ahsa/",
    "contact": "https://www.rukn-eltatawer.com/sa/contact-us/",
    "home_cleaning": "https://www.rukn-eltatawer.com/sa/home-cleaning-ahsa/",
    "ac_wash": "https://www.rukn-eltatawer.com/sa/ac-cleaning-washing-ahsa/",
}

MEDIA = {
    "c1": 2897, "c2": 2895, "c3": 2894, "c4": 2896,
    "bath": 2784, "bath2": 2776, "tank": 2689, "wall": 2610,
    "floor": 2609, "tools": 2786, "equip": 2600, "net": 2894,
    "clean2": 2869, "temp": 2612, "repair": 2629, "elec": 2690,
    "pipe": 2812, "toolbox": 2733,
}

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
        "angle": angle,
    }

B = [CATEGORY_SERVICES, CATEGORY_CLEANING]
AUDIT_SERVICES = [
    {
        "service": "تنظيف منازل",
        "title": "شركة تنظيف المنازل بالأحساء",
        "focus": "تنظيف منازل في الأحساء",
        "slug": "home-cleaning-ahsa",
        "key": "home_general",
        "categories": [CATEGORY_SERVICES, CATEGORY_HOUSE, CATEGORY_CLEANING],
        "angle": "existing",
    },
    T("تنظيف فلل", "تنظيف فلل في الأحساء", "villa-cleaning-ahsa", "villa", "c1", "🏡", B+[CATEGORY_VILLA],
      "تنظيف فلل بمساحات كبيرة مع توزيع فرق حسب الأجنحة"),
    T("تنظيف شقق", "تنظيف شقق في الأحساء", "apartment-cleaning-ahsa", "apartment", "c2", "🏢", B+[CATEGORY_APT],
      "تنظيف شقق مع مراعاة الجيران والمصاعد والمساحات الضيقة"),
    T("تنظيف مجالس", "تنظيف مجالس في الأحساء", "majlis-cleaning-ahsa", "majlis", "c3", "🛋️", B,
      "تنظيف أرضيات وفرش المجالس من آثار الضيوف والقهوة"),
    T("تنظيف كنب", "تنظيف كنب في الأحساء", "sofa-cleaning-ahsa", "sofa", "tools", "💺", B+[CATEGORY_CARPET],
      "تنظيف كنبات حسب نوع القماش واستخراج البقع"),
    T("تنظيف سجاد وموكيت", "تنظيف سجاد وموكيت في الأحساء", "carpet-cleaning-ahsa", "carpet", "floor", "🧶", B+[CATEGORY_CARPET],
      "غسيل سجاد وموكيت من الغبار والبقع مع تجفيف مناسب"),
    T("تنظيف بالبخار", "تنظيف بالبخار في الأحساء", "steam-cleaning-ahsa", "steam", "temp", "♨️", B,
      "تنظيف ببخار لأسطح مناسبة لتقليل المواد القاسية"),
    T("تنظيف خزانات", "تنظيف خزانات في الأحساء", "water-tank-cleaning-ahsa", "tank", "tank", "🛢️", B+[CATEGORY_TANK],
      "تفريغ وتنظيف خزانات المياه من الترسبات قبل إعادة التعبئة"),
    T("تنظيف واجهات المباني", "تنظيف واجهات المباني في الأحساء", "building-facade-cleaning-ahsa", "facade", "wall", "🏗️", B,
      "تنظيف واجهات من غبار الأحساء وآثار الأمطار"),
    T("تنظيف واجهات زجاجية", "تنظيف واجهات زجاجية في الأحساء", "glass-facade-cleaning-ahsa", "glass", "equip", "🪟", B,
      "تنظيف زجاج واجهات دون خدش مع إزالة أملاح وغبار"),
    T("تنظيف بعد البناء والتشطيب", "تنظيف بعد البناء والتشطيب في الأحساء", "post-construction-cleaning-ahsa", "postbuild", "toolbox", "🧱", B,
      "إزالة مخلفات البناء والغبار الدقيق بعد التشطيب"),
    T("تنظيف مطابخ", "تنظيف مطابخ في الأحساء", "kitchen-cleaning-ahsa", "kitchen", "clean2", "🍽️", B,
      "إزالة دهون المطابخ عن الأسطح والشفاط والخزائن"),
    T("تنظيف حمامات", "تنظيف حمامات في الأحساء", "bathroom-deep-cleaning-ahsa", "bathroom", "bath", "🚿", B,
      "إزالة تكلسات وعفن سطحي من الحمامات والأدوات الصحية"),
    T("تنظيف مراتب", "تنظيف مراتب في الأحساء", "mattress-cleaning-ahsa", "mattress", "c4", "🛏️", B,
      "تنظيف مراتب من الغبار والروائح والبقع السطحية"),
    T("تنظيف ستائر", "تنظيف ستائر في الأحساء", "curtain-cleaning-ahsa", "curtains", "net", "🪟", B,
      "تنظيف ستائر حسب النوع مع إعادة التعليق"),
    T("جلي رخام", "جلي رخام في الأحساء", "marble-polishing-ahsa", "marble", "repair", "✨", B+[CATEGORY_MARBLE],
      "جلي وتلميع رخام لاستعادة لمعان الأرضيات"),
    T("جلي بلاط", "جلي بلاط في الأحساء", "tile-polishing-ahsa", "tile", "pipe", "🔷", B,
      "جلي بلاط وإعادة مظهر الفواصل والأرضيات الباهتة"),
    T("تنظيف وتعقيم المنازل", "تنظيف وتعقيم المنازل في الأحساء", "home-cleaning-disinfection-ahsa", "disinfect", "elec", "🧴", B+[CATEGORY_HOUSE],
      "تنظيف مع تعقيم نقاط لمس عالية كبند قائمة واحد"),
    T("تنظيف المداخن والشفاطات", "تنظيف المداخن والشفاطات في الأحساء", "chimney-hood-cleaning-ahsa", "hoods", "bath2", "🔥", B,
      "إزالة دهون وغبار من شفاطات ومداخن ضمن بند القائمة"),
]

CREATE_TARGETS = [t for t in AUDIT_SERVICES if t["key"] != "home_general"]
