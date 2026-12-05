# -*- coding: utf-8 -*-
"""RSCA-19 Ahsa batch 11 targets: carpentry first, then aluminum/glass (~16)."""

CITY_AR = "الأحساء"
PHONE_DISPLAY = "0552481093"
PHONE_E164 = "+966552481093"
PHONE_WA = "966552481093"

CATEGORY_SERVICES = 2457
CATEGORY_FINISH = 2345
CATEGORY_KITCHEN_INSTALL = 2712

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
    "wall": 2610,
    "floor": 2609,
    "repair": 2629,
    "tools": 2786,
    "toolbox": 2733,
    "equip": 2600,
    "temp": 2612,
}

F = [CATEGORY_SERVICES, CATEGORY_FINISH]
FK = [CATEGORY_SERVICES, CATEGORY_FINISH, CATEGORY_KITCHEN_INSTALL]


def T(service, title, slug, key, family, media, emoji, cats, angle):
    return {
        "service": service,
        "title": title,
        "focus": title,
        "slug": slug,
        "key": key,
        "family": family,  # "carpentry" | "glass"
        "media": media,
        "emoji": emoji,
        "categories": cats,
        "angle": angle,
    }


# Carpentry first (wood element → measure/detail → install/maintain), then aluminum/glass.
CREATE_TARGETS = [
    T(
        "نجار أثاث",
        "نجار أثاث في الأحساء",
        "carpenter-furniture-ahsa",
        "carpenter_furniture",
        "carpentry",
        "toolbox",
        "🪵",
        F,
        "نجارة أثاث بقياس وتفصيل ثم تجميع وضبط إغلاق للأدراج والأبواب",
    ),
    T(
        "نجار منازل",
        "نجار منازل في الأحساء",
        "home-carpenter-ahsa",
        "home_carpenter",
        "carpentry",
        "tools",
        "🏠",
        F,
        "نجارة منازل للأبواب والدواليب والتفاصيل الخشبية داخل البيت",
    ),
    T(
        "تركيب أبواب خشبية",
        "تركيب أبواب خشبية في الأحساء",
        "wooden-doors-installation-ahsa",
        "wood_doors_install",
        "carpentry",
        "c1",
        "🚪",
        F,
        "تركيب أبواب خشبية بعد قياس الفتحة وضبط المفصلات والإحكام",
    ),
    T(
        "صيانة أبواب خشبية",
        "صيانة أبواب خشبية في الأحساء",
        "wooden-doors-maintenance-ahsa",
        "wood_doors_maint",
        "carpentry",
        "repair",
        "🔧",
        F,
        "صيانة أبواب خشبية تعالج التمدد والصرير والمفصلات دون استبدال عشوائي",
    ),
    T(
        "تركيب مطابخ",
        "تركيب مطابخ في الأحساء",
        "kitchen-installation-ahsa",
        "kitchen_install",
        "carpentry",
        "c2",
        "🍳",
        FK,
        "تركيب مطابخ خشبية/جاهزة بقياس الحائط والمناسيب قبل التثبيت",
    ),
    T(
        "تفصيل خزائن",
        "تفصيل خزائن في الأحساء",
        "custom-cabinets-ahsa",
        "custom_cabinets",
        "carpentry",
        "wall",
        "📦",
        F,
        "تفصيل خزائن حسب المقاس مع اختيار الخامة وتوزيع الأرفف",
    ),
    T(
        "تركيب دواليب",
        "تركيب دواليب في الأحساء",
        "wardrobes-installation-ahsa",
        "wardrobes",
        "carpentry",
        "c3",
        "👔",
        F,
        "تركيب دواليب غرف بقياس السقف والجدران ثم ضبط الأبواب والسكة",
    ),
    T(
        "إصلاح أثاث خشبي",
        "إصلاح أثاث خشبي في الأحساء",
        "wooden-furniture-repair-ahsa",
        "wood_repair",
        "carpentry",
        "equip",
        "🪚",
        F,
        "إصلاح أثاث خشبي يعالج الكسر والمفصلات والتشقق قبل إعادة التشطيب",
    ),
    T(
        "تركيب شبابيك",
        "تركيب شبابيك في الأحساء",
        "windows-installation-ahsa",
        "windows",
        "glass",
        "c4",
        "🪟",
        F,
        "تركيب شبابيك بقياس الفتحة واختيار القطاع والزجاج ثم إحكام العزل",
    ),
    T(
        "تركيب أبواب ألمنيوم",
        "تركيب أبواب ألمنيوم في الأحساء",
        "aluminum-doors-installation-ahsa",
        "alum_doors",
        "glass",
        "temp",
        "🚪",
        F,
        "تركيب أبواب ألمنيوم بعد تحديد القطاع والإكسسوارات والأمان",
    ),
    T(
        "تركيب ألمنيوم",
        "تركيب ألمنيوم في الأحساء",
        "aluminum-installation-ahsa",
        "aluminum",
        "glass",
        "tools",
        "📐",
        F,
        "تركيب ألمنيوم للواجهات والفتحات بقطاع مناسب للحر والغبار",
    ),
    T(
        "تركيب زجاج",
        "تركيب زجاج في الأحساء",
        "glass-installation-ahsa",
        "glass",
        "glass",
        "c1",
        "🪞",
        F,
        "تركيب زجاج بعد قياس دقيق واختيار السماكة ونوع التثبيت",
    ),
    T(
        "تركيب زجاج سكوريت",
        "تركيب زجاج سكوريت في الأحساء",
        "tempered-glass-installation-ahsa",
        "tempered_glass",
        "glass",
        "c2",
        "🛡️",
        F,
        "تركيب زجاج سكوريت بمقاسات نهائية غير قابلة للتعديل بعد التقسية",
    ),
    T(
        "تركيب فواصل زجاجية",
        "تركيب فواصل زجاجية في الأحساء",
        "glass-partitions-ahsa",
        "glass_partitions",
        "glass",
        "wall",
        "🧱",
        F,
        "تركيب فواصل زجاجية لتقسيم الفراغ مع قطاع وإحكام مناسبين",
    ),
    T(
        "صيانة أبواب أوتوماتيكية",
        "صيانة أبواب أوتوماتيكية في الأحساء",
        "automatic-doors-maintenance-ahsa",
        "auto_doors",
        "glass",
        "equip",
        "⚙️",
        F,
        "صيانة أبواب أوتوماتيكية للمستشعرات والمسار والمحرك دون تأخير أمان",
    ),
    T(
        "حداد أبواب ونوافذ",
        "حداد أبواب ونوافذ في الأحساء",
        "blacksmith-doors-windows-ahsa",
        "blacksmith",
        "glass",
        "repair",
        "🛠️",
        F,
        "حدادة أبواب ونوافذ معدنية بقياس الفتحة ولحام وتثبيت آمن",
    ),
]

AUDIT_SERVICES = CREATE_TARGETS
