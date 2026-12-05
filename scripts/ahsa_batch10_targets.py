# -*- coding: utf-8 -*-
"""RSCA-18 Ahsa batch 10 targets: renovation / paint / finishing (~19)."""

CITY_AR = "الأحساء"
PHONE_DISPLAY = "0552481093"
PHONE_E164 = "+966552481093"
PHONE_WA = "966552481093"

CATEGORY_SERVICES = 2457
CATEGORY_RENO_PARENT = 2344
CATEGORY_FINISH_PARENT = 2345
CATEGORY_OLD_HOUSE = 2693
CATEGORY_BATH = 2690
CATEGORY_KITCHEN = 2691
CATEGORY_BUILDING = 2692
CATEGORY_CRACKS = 2695
CATEGORY_INTERIOR_PAINT = 2721
CATEGORY_EXTERIOR_PAINT = 2722
CATEGORY_DECOR = 2723
CATEGORY_GYPSUM = 2650
CATEGORY_WALLPAPER = 2707
CATEGORY_FLOORING = 2701

INTERNAL_LINKS = {
    "services": "https://www.rukn-eltatawer.com/sa/services/",
    "ahsa_city": "https://www.rukn-eltatawer.com/sa/cities/ahsa/",
    "contact": "https://www.rukn-eltatawer.com/sa/contact-us/",
    "home_cleaning": "https://www.rukn-eltatawer.com/sa/home-cleaning-ahsa/",
}

MEDIA = {
    "c1": 2897, "c2": 2895, "c3": 2894, "c4": 2896,
    "wall": 2610, "floor": 2609, "repair": 2629, "tools": 2786,
    "toolbox": 2733, "equip": 2600, "temp": 2612, "elec": 2690,
}

def T(service, title, slug, key, media, emoji, cats, angle):
    return {
        "service": service, "title": title, "focus": title, "slug": slug, "key": key,
        "media": media, "emoji": emoji, "categories": cats, "angle": angle,
    }

R = [CATEGORY_SERVICES, CATEGORY_RENO_PARENT]
F = [CATEGORY_SERVICES, CATEGORY_FINISH_PARENT]

CREATE_TARGETS = [
    T("ترميم منازل", "ترميم منازل في الأحساء", "home-renovation-ahsa", "home_reno",
      "wall", "🏚️", R + [CATEGORY_OLD_HOUSE], "تشخيص حالة المنزل ثم ترميم مرحلي بالمواد المناسبة"),
    T("ترميم فلل", "ترميم فلل في الأحساء", "villa-renovation-ahsa", "villa_reno",
      "c1", "🏡", R, "ترميم فلل بمساحات أكبر وواجهات ومجالس متعددة المراحل"),
    T("ترميم شقق", "ترميم شقق في الأحساء", "apartment-renovation-ahsa", "apt_reno",
      "c2", "🏢", R, "ترميم شقق مع مراعاة الجيران والممرات المشتركة"),
    T("ترميم حمامات", "ترميم حمامات في الأحساء", "bathroom-renovation-ahsa", "bath_reno",
      "repair", "🚿", R + [CATEGORY_BATH], "ترميم حمامات يعالج الرطوبة والعزل قبل التشطيب"),
    T("ترميم مطابخ", "ترميم مطابخ في الأحساء", "kitchen-renovation-ahsa", "kit_reno",
      "toolbox", "🍳", R + [CATEGORY_KITCHEN], "ترميم مطابخ يرتّب الأسطح والسباكة الظاهرة قبل الدهان"),
    T("ترميم واجهات", "ترميم واجهات في الأحساء", "facade-renovation-ahsa", "facade_reno",
      "c3", "🏗️", R, "ترميم واجهات يعالج التشققات والطلاء الخارجي بأمان ارتفاع"),
    T("صيانة مباني", "صيانة مباني في الأحساء", "building-maintenance-ahsa", "bldg_maint",
      "equip", "🛠️", R + [CATEGORY_BUILDING], "صيانة مباني دورية لنقاط الضعف قبل تفاقم الضرر"),
    T("معالجة شروخ", "معالجة شروخ في الأحساء", "crack-repair-ahsa", "cracks_wide",
      "repair", "🧱", R + [CATEGORY_CRACKS], "معالجة شروخ ظاهرة بعرض ملحوظ بعد تشخيص السبب"),
    T("معالجة تشققات", "معالجة تشققات في الأحساء", "hairline-crack-repair-ahsa", "cracks_fine",
      "wall", "🩹", R + [CATEGORY_CRACKS], "معالجة تشققات سطحية ودهانية قبل إعادة الطلاء"),
    T("دهانات داخلية", "دهانات داخلية في الأحساء", "interior-painting-ahsa", "paint_in",
      "c4", "🎨", F + [CATEGORY_INTERIOR_PAINT], "دهانات داخلية بتجهيز سطح وتسلسل طبقات واضح"),
    T("دهانات خارجية", "دهانات خارجية في الأحساء", "exterior-painting-ahsa", "paint_out",
      "temp", "☀️", F + [CATEGORY_EXTERIOR_PAINT], "دهانات خارجية تتحمل حر وغبار الأحساء بعد تحضير الواجهة"),
    T("دهانات ديكورية", "دهانات ديكورية في الأحساء", "decorative-painting-ahsa", "paint_deco",
      "tools", "✨", F + [CATEGORY_DECOR], "دهانات ديكورية وتأثيرات جدارية بعد تجربة عينة على الجدار"),
    T("تركيب جبس", "تركيب جبس في الأحساء", "gypsum-board-ahsa", "gypsum",
      "wall", "📐", F + [CATEGORY_GYPSUM], "تركيب جبس بورد وقواطع وأسقف خفيفة بتسلسل تثبيت سليم"),
    T("تركيب سيراميك", "تركيب سيراميك في الأحساء", "ceramic-installation-ahsa", "ceramic",
      "floor", "🧩", F, "تركيب سيراميك بمناسيب واستقامة وفاصل مناسب للرطوبة"),
    T("تركيب بلاط", "تركيب بلاط في الأحساء", "tile-installation-ahsa", "tile",
      "floor", "⬜", F, "تركيب بلاط أرضيات/جدران بعد تجهيز السطح وميول الصرف"),
    T("تركيب رخام", "تركيب رخام في الأحساء", "marble-installation-ahsa", "marble",
      "floor", "🪨", F, "تركيب رخام بحذر كسر وتسوية قبل الجلي إن لزم"),
    T("تركيب ورق جدران", "تركيب ورق جدران في الأحساء", "wallpaper-ahsa", "wallpaper",
      "c1", "🧻", F + [CATEGORY_WALLPAPER], "تركيب ورق جدران على سطح مستوٍ مع مطابقة النقش"),
    T("تشطيب", "تشطيب منازل في الأحساء", "home-finishing-ahsa", "finishing",
      "c2", "🏁", F, "تشطيب منازل يجمع تسلسل الدهان والأرضيات والتفاصيل النهائية"),
    T("تركيب أرضيات", "تركيب أرضيات في الأحساء", "flooring-installation-ahsa", "flooring",
      "floor", "🪵", F + [CATEGORY_FLOORING], "تركيب أرضيات خشب/باركيه أو بدائل بعد تسوية القاعدة"),
]

AUDIT_SERVICES = CREATE_TARGETS
