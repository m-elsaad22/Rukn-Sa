# -*- coding: utf-8 -*-
"""RSCA-17 Ahsa batch 9 targets: furniture moving / packing / storage."""

CITY_AR = "الأحساء"
PHONE_DISPLAY = "0552481093"
PHONE_E164 = "+966552481093"
PHONE_WA = "966552481093"

CATEGORY_SERVICES = 2457
CATEGORY_MOVING = 2775
CATEGORY_FURNITURE_PACK = 3675

INTERNAL_LINKS = {
    "services": "https://www.rukn-eltatawer.com/sa/services/",
    "ahsa_city": "https://www.rukn-eltatawer.com/sa/cities/ahsa/",
    "contact": "https://www.rukn-eltatawer.com/sa/contact-us/",
    "home_cleaning": "https://www.rukn-eltatawer.com/sa/home-cleaning-ahsa/",
}

MEDIA = {
    "c1": 2897, "c2": 2895, "c3": 2894, "c4": 2896,
    "toolbox": 2733, "tools": 2786, "equip": 2600, "repair": 2629,
    "wall": 2610, "temp": 2612,
}

def T(service, title, slug, key, media, emoji, cats, angle):
    return {
        "service": service, "title": title, "focus": title, "slug": slug, "key": key,
        "media": media, "emoji": emoji, "categories": cats, "angle": angle,
    }

B = [CATEGORY_SERVICES, CATEGORY_MOVING, CATEGORY_FURNITURE_PACK]
CREATE_TARGETS = [
    T("نقل عفش", "نقل عفش في الأحساء", "furniture-moving-ahsa", "moving",
      "c1", "📦", B, "نقل عفش داخل الأحساء بمسار واضح من التحضير إلى التسليم"),
    T("نقل عفش منازل وفلل", "نقل عفش منازل وفلل في الأحساء", "villa-house-moving-ahsa", "villa",
      "c2", "🏠", B, "نقل عفش منازل وفلل بأحجام أكبر وممرات ومداخل مختلفة"),
    T("نقل عفش شقق", "نقل عفش شقق في الأحساء", "apartment-moving-ahsa", "apartment",
      "c3", "🏢", B, "نقل عفش شقق مع مصاعد وممرات ضيقة وتنسيق عمارة"),
    T("نقل عفش بين المدن", "نقل عفش بين المدن من الأحساء", "intercity-moving-ahsa", "intercity",
      "equip", "🚚", B, "نقل عفش بين المدن انطلاقاً من الأحساء مع تغليف وحماية الطريق"),
    T("فك وتركيب الأثاث", "فك وتركيب الأثاث في الأحساء", "furniture-disassembly-assembly-ahsa", "assembly",
      "toolbox", "🧰", B, "فك وتركيب أثاث بأمان مع حفظ البراغي وترتيب القطع"),
    T("تغليف الأثاث", "تغليف الأثاث في الأحساء", "furniture-packing-ahsa", "packing",
      "tools", "🎁", B, "تغليف أثاث يحمي الزوايا والزجاج والأسطح قبل النقل أو التخزين"),
    T("تخزين الأثاث", "تخزين الأثاث في الأحساء", "furniture-storage-ahsa", "storage",
      "wall", "🏭", B, "تخزين أثاث لفترة مؤقتة مع جرد وحماية من الغبار والرطوبة"),
    T("نقل مكاتب وشركات", "نقل مكاتب وشركات في الأحساء", "office-company-moving-ahsa", "office",
      "c4", "💼", B, "نقل مكاتب وشركات بتقليل توقف العمل وجرد الأجهزة والملفات"),
]
AUDIT_SERVICES = CREATE_TARGETS
