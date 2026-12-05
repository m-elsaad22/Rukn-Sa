# -*- coding: utf-8 -*-
"""RSCA-15 Ahsa batch 7 targets: specialized pest control."""

CITY_AR = "الأحساء"
PHONE_DISPLAY = "0552481093"
PHONE_E164 = "+966552481093"
PHONE_WA = "966552481093"

CATEGORY_SERVICES = 2457
CATEGORY_PEST = 83
CATEGORY_ROACH = 2764
CATEGORY_TERMITE = 2644
CATEGORY_ANT = 3677
CATEGORY_BEDBUG = 2768
CATEGORY_RODENT = 2765
CATEGORY_MOSQUITO = 3679
CATEGORY_SNAKE = 3681

INTERNAL_LINKS = {
    "services": "https://www.rukn-eltatawer.com/sa/services/",
    "ahsa_city": "https://www.rukn-eltatawer.com/sa/cities/ahsa/",
    "contact": "https://www.rukn-eltatawer.com/sa/contact-us/",
    "pest": "https://www.rukn-eltatawer.com/sa/pest-control-ahsa/",
    "home_cleaning": "https://www.rukn-eltatawer.com/sa/home-cleaning-ahsa/",
}

MEDIA = {
    "c1": 2897, "c2": 2895, "c3": 2894, "c4": 2896,
    "equip": 2600, "toolbox": 2733, "tools": 2786, "temp": 2612,
    "wall": 2610, "floor": 2609, "elec": 2690, "repair": 2629,
}

def T(service, title, slug, key, media, emoji, cats, angle):
    return {"service": service, "title": title, "focus": title, "slug": slug, "key": key,
            "media": media, "emoji": emoji, "categories": cats, "angle": angle}

B = [CATEGORY_SERVICES, CATEGORY_PEST]
AUDIT_SERVICES = [
    {
        "service": "مكافحة حشرات",
        "title": "شركة مكافحة الحشرات بالأحساء",
        "focus": "مكافحة حشرات في الأحساء",
        "slug": "pest-control-ahsa",
        "key": "pest_general",
        "categories": B,
        "angle": "existing",
    },
    T("رش مبيدات", "رش مبيدات في الأحساء", "pesticide-spraying-ahsa", "spray", "equip", "🧴", B,
      "رش مبيدات موجّه بعد تحديد الآفة ومساراتها مع احتياطات أمان للسكان"),
    T("صراصير", "مكافحة الصراصير في الأحساء", "cockroach-control-ahsa", "roach", "c1", "🪳", B+[CATEGORY_ROACH],
      "مكافحة صراصير المطابخ والصرف بطعوم ورش نقطي حسب شدة الإصابة"),
    T("نمل أبيض", "مكافحة النمل الأبيض في الأحساء", "termite-control-ahsa", "termite", "wall", "🪵", B+[CATEGORY_TERMITE],
      "كشف ومعالجة النمل الأبيض في الخشب والتربة حول المباني"),
    T("نمل", "مكافحة النمل في الأحساء", "ant-control-ahsa", "ant", "floor", "🐜", B+[CATEGORY_ANT],
      "قطع مسارات النمل المنزلي ومعالجة الأعشاش الظاهرة والمخفية"),
    T("بق", "مكافحة بق الفراش في الأحساء", "bed-bug-control-ahsa", "bedbug", "c2", "🛏️", B+[CATEGORY_BEDBUG],
      "معالجة بق الفراش في الأسرّة والغرف مع فحص نقاط الاختباء"),
    T("فئران وقوارض", "مكافحة الفئران والقوارض في الأحساء", "rodent-control-ahsa", "rodent", "toolbox", "🐀", B+[CATEGORY_RODENT],
      "مكافحة فئران وقوارض بسد المنافذ والمصائد والمتابعة"),
    T("ناموس وبعوض", "مكافحة الناموس والبعوض في الأحساء", "mosquito-control-ahsa", "mosquito", "temp", "🦟", B+[CATEGORY_MOSQUITO],
      "تقليل ناموس وبعوض عبر معالجة مواقع التوالد والرش المناسب"),
    T("ذباب", "مكافحة الذباب في الأحساء", "fly-control-ahsa", "fly", "c3", "🪰", B+[CATEGORY_MOSQUITO],
      "مكافحة ذباب المنازل والمطابخ بمعالجة المصدر ونقاط الدخول"),
    T("عناكب", "مكافحة العناكب في الأحساء", "spider-control-ahsa", "spider", "tools", "🕷", B,
      "إزالة عناكب وخيوطها ومعالجة الزوايا والمناطق المظلمة"),
    T("عقارب", "مكافحة العقارب في الأحساء", "scorpion-control-ahsa", "scorpion", "repair", "🦂", B,
      "تقليل تواجد العقارب حول المنازل بفحص المحيطات والمعالجة الوقائية"),
    T("ثعابين", "مكافحة الثعابين في الأحساء", "snake-control-ahsa", "snake", "elec", "🐍", B+[CATEGORY_SNAKE],
      "استجابة آمنة لظهور ثعابين مع فحص المنافذ والملاجئ حول العقار"),
    T("حمام وطيور", "مكافحة الحمام والطيور في الأحساء", "pigeon-bird-control-ahsa", "birds", "c4", "🐦", B,
      "ابعاد حمام وطيور عن الأسطح والواجهات بوسائل ردع وتركيب مناسب"),
]

CREATE_TARGETS = [t for t in AUDIT_SERVICES if t["key"] != "pest_general"]
