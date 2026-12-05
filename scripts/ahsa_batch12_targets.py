# -*- coding: utf-8 -*-
"""RSCA-20 Ahsa batch 12 targets: awnings/fences + gardens/pools (~19).

Skip عزل مسابح — already drafted in batch 2 (pool-waterproofing-ahsa / 24175).
"""

CITY_AR = "الأحساء"
PHONE_DISPLAY = "0552481093"
PHONE_E164 = "+966552481093"
PHONE_WA = "966552481093"

CATEGORY_SERVICES = 2457
CATEGORY_LANDSCAPE = 2776
CATEGORY_POOL_SVCS = 2364
CATEGORY_AWNINGS = 2739
CATEGORY_PERGOLA = 2734
CATEGORY_ARBOR = 2735
CATEGORY_TURF = 2731
CATEGORY_SEATING = 2733
CATEGORY_WATERFALL = 2737
CATEGORY_POOL_MAINT = 2661
CATEGORY_POOL_CLEAN = 3669

INTERNAL_LINKS = {
    "services": "https://www.rukn-eltatawer.com/sa/services/",
    "ahsa_city": "https://www.rukn-eltatawer.com/sa/cities/ahsa/",
    "contact": "https://www.rukn-eltatawer.com/sa/contact-us/",
    "home_cleaning": "https://www.rukn-eltatawer.com/sa/home-cleaning-ahsa/",
    "pool_waterproof": "https://www.rukn-eltatawer.com/sa/?p=24175",
}

MEDIA = {
    "c1": 2897,
    "c2": 2895,
    "c3": 2894,
    "c4": 2896,
    "wall": 2610,
    "floor": 2609,
    "repair": 2629,
    "tools": 2786,
    "toolbox": 2733,
    "equip": 2600,
    "temp": 2612,
}

L = [CATEGORY_SERVICES, CATEGORY_LANDSCAPE]
P = [CATEGORY_SERVICES, CATEGORY_POOL_SVCS]
A = [CATEGORY_SERVICES, CATEGORY_LANDSCAPE, CATEGORY_AWNINGS]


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


# Audit includes عزل مسابح to record skip; CREATE_TARGETS excludes it.
AUDIT_SERVICES = [
    T("تركيب مظلات", "تركيب مظلات في الأحساء", "awnings-installation-ahsa", "awnings",
      "c1", "⛱️", A, "مظلات ظل بعد قراءة الفراغ والغرض ثم نظام القماش/الهيكل"),
    T("تركيب سواتر", "تركيب سواتر في الأحساء", "fences-screens-ahsa", "screens",
      "wall", "🧱", A, "سواتر خصوصية بارتفاع ومواد تناسب الشارع والغبار"),
    T("تركيب برجولات", "تركيب برجولات في الأحساء", "pergola-installation-ahsa", "pergola",
      "c2", "🏡", L + [CATEGORY_PERGOLA], "برجولات جلوس بظل جزئي وهيكل ثابت على الحوش"),
    T("تركيب عرائش خشبية", "تركيب عرائش خشبية في الأحساء", "wooden-arbor-ahsa", "arbor",
      "toolbox", "🪵", L + [CATEGORY_ARBOR], "عرائش خشبية للظل والتسلق مع حماية من الحر"),
    T("تركيب هنجر", "تركيب هنجر في الأحساء", "hangar-installation-ahsa", "hangar",
      "equip", "🏗️", A, "هنجر معدني لتغطية مواقف أو مخازن بقياس الفتحة"),
    T("بناء أسوار طابوق", "بناء أسوار طابوق في الأحساء", "block-fences-ahsa", "block_fences",
      "repair", "🧱", L, "أسوار طابوق لحدود العقار مع استقامة وارتفاع مناسب"),
    T("تنسيق حدائق", "تنسيق حدائق في الأحساء", "landscaping-ahsa", "landscaping",
      "c3", "🌿", L, "تنسيق حدائق يوزّع الظل والزراعة والممرات حسب الفراغ"),
    T("تركيب عشب صناعي", "تركيب عشب صناعي في الأحساء", "artificial-grass-ahsa", "turf",
      "floor", "🟢", L + [CATEGORY_TURF], "عشب صناعي بعد تسوية القاعدة وتصريف حر/ماء"),
    T("تركيب عشب جداري", "تركيب عشب جداري في الأحساء", "grass-wall-ahsa", "grass_wall",
      "wall", "🪴", L + [CATEGORY_TURF], "عشب جداري لواجهة أو جلسة مع تثبيت يتحمل الغبار"),
    T("إنشاء جلسات حدائق", "إنشاء جلسات حدائق في الأحساء", "garden-seating-ahsa", "seating",
      "c4", "🪑", L + [CATEGORY_SEATING], "جلسات خارجية بظل ومفروشات مناسبة لحر الأحساء"),
    T("تركيب شلالات اصطناعية", "تركيب شلالات اصطناعية في الأحساء", "artificial-waterfall-ahsa", "waterfall",
      "tools", "💧", L + [CATEGORY_WATERFALL], "شلالات اصطناعية بدورة ماء وصخور/تشطيب متماسك"),
    T("تركيب نوافير جدارية", "تركيب نوافير جدارية في الأحساء", "wall-fountain-ahsa", "fountain",
      "wall", "⛲", L, "نوافير جدارية بمضخة هادئة وتشطيب يتحمل الشمس"),
    T("قص عشب طبيعي", "قص عشب طبيعي في الأحساء", "natural-grass-cutting-ahsa", "grass_cut",
      "temp", "✂️", L, "قص نجيل طبيعي بارتفاع مناسب وجدول موسمي"),
    T("تنظيف حدائق", "تنظيف حدائق في الأحساء", "garden-cleaning-ahsa", "garden_clean",
      "equip", "🧹", L, "تنظيف حدائق من الأوراق والغبار وبقايا القص"),
    T("تصميم حدائق أسطح", "تصميم حدائق أسطح في الأحساء", "roof-garden-ahsa", "roof_garden",
      "c1", "🏙️", L, "حدائق أسطح بخفة حمل وتصريف وعزل تحت الطبقة"),
    T("تنظيف مسابح", "تنظيف مسابح في الأحساء", "pool-cleaning-ahsa", "pool_clean",
      "c2", "🏊", P + [CATEGORY_POOL_CLEAN], "تنظيف مسابح للجدران والقاع والفلاتر دون خلط عزل"),
    T("صيانة مسابح", "صيانة مسابح في الأحساء", "pool-maintenance-ahsa", "pool_maint",
      "tools", "🔧", P + [CATEGORY_POOL_MAINT], "صيانة مسابح لكيمياء الماء والمعدات بجدول موسمي"),
    T("مضخات المسابح", "مضخات المسابح في الأحساء", "pool-pumps-ahsa", "pool_pumps",
      "equip", "⚙️", P, "مضخات مسابح: اختيار وتركيب/استبدال حسب التدفق والضوضاء"),
    T("فلاتر المسابح", "فلاتر المسابح في الأحساء", "pool-filters-ahsa", "pool_filters",
      "repair", "🧰", P, "فلاتر مسابح: غسيل/استبدال رمل أو خرطوش حسب الضغط"),
    # Skip duplicate — audited only
    T("عزل مسابح", "عزل مسابح في الأحساء", "pool-waterproofing-ahsa", "pool_waterproof",
      "wall", "🛡️", P, "موجود من دفعة العزل — لا مسودة جديدة"),
]

CREATE_TARGETS = [t for t in AUDIT_SERVICES if t["key"] != "pool_waterproof"]
