# -*- coding: utf-8 -*-
"""RSCA-16 Ahsa batch 8 targets: electrical / lighting / systems."""

CITY_AR = "الأحساء"
PHONE_DISPLAY = "0552481093"
PHONE_E164 = "+966552481093"
PHONE_WA = "966552481093"

CATEGORY_SERVICES = 2457
CATEGORY_ELEC_PARENT = 2590
CATEGORY_HOME_ELECTRICIAN = 3673
CATEGORY_ELEC_MAINT = 2592
CATEGORY_CAMERA = 2663

INTERNAL_LINKS = {
    "services": "https://www.rukn-eltatawer.com/sa/services/",
    "ahsa_city": "https://www.rukn-eltatawer.com/sa/cities/ahsa/",
    "contact": "https://www.rukn-eltatawer.com/sa/contact-us/",
    "pest": "https://www.rukn-eltatawer.com/sa/pest-control-ahsa/",
    "home_cleaning": "https://www.rukn-eltatawer.com/sa/home-cleaning-ahsa/",
}

MEDIA = {
    "elec": 2690,
    "tools": 2786,
    "toolbox": 2733,
    "repair": 2629,
    "equip": 2600,
    "temp": 2612,
    "wall": 2610,
    "c1": 2897,
    "c2": 2895,
    "c3": 2894,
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

B = [CATEGORY_SERVICES, CATEGORY_ELEC_PARENT]
CREATE_TARGETS = [
    T("كهربائي منازل", "كهربائي منازل في الأحساء", "home-electrician-ahsa", "electrician",
      "elec", "🔌", B + [CATEGORY_HOME_ELECTRICIAN],
      "زيارة كهربائي منازل للفحص والتشخيص الآمن قبل أي تدخل"),
    T("تأسيس وتمديد كهرباء", "تأسيس وتمديد كهرباء في الأحساء", "electrical-wiring-ahsa", "wiring",
      "wall", "🛠️", B + [CATEGORY_ELEC_MAINT],
      "تأسيس وتمديد دوائر كهرباء سكنية بمسارات واضحة ولوحة منظمة"),
    T("صيانة كهرباء المنازل", "صيانة كهرباء المنازل في الأحساء", "home-electrical-maintenance-ahsa", "maint",
      "toolbox", "🔧", B + [CATEGORY_ELEC_MAINT],
      "صيانة دورية ونقاط ضعف في كهرباء المنزل قبل تفاقم العطل"),
    T("إصلاح أعطال الكهرباء", "إصلاح أعطال الكهرباء في الأحساء", "electrical-fault-repair-ahsa", "fault",
      "repair", "⚡", B + [CATEGORY_ELEC_MAINT],
      "تشخيص وإصلاح أعطال محددة بعد عزل آمن للدائرة"),
    T("كشف التماس كهربائي", "كشف التماس كهربائي في الأحساء", "electrical-short-circuit-detection-ahsa", "short",
      "temp", "🚨", B + [CATEGORY_ELEC_MAINT],
      "تتبع التماس والشرر ومواضع الحرارة غير الطبيعية بأمان"),
    T("تركيب إنارة ونجف", "تركيب إنارة ونجف في الأحساء", "lighting-chandelier-installation-ahsa", "lighting",
      "c1", "💡", B,
      "تركيب إنارة ونجف مع تحقق الحمل والتثبيت الآمن للسقف"),
    T("تركيب أفياش ومفاتيح", "تركيب أفياش ومفاتيح في الأحساء", "switches-outlets-installation-ahsa", "outlets",
      "tools", "🔲", B,
      "تركيب أفياش ومفاتيح بمواضع صحيحة وعزل سليم للأطراف"),
    T("صيانة لوحات الكهرباء", "صيانة لوحات الكهرباء في الأحساء", "electrical-panel-maintenance-ahsa", "panel",
      "equip", "📦", B + [CATEGORY_ELEC_MAINT],
      "فحص وتنظيم لوحة القواطع وتحديد دوائر ضعيفة أو محملة زيادة"),
    T("تركيب كاميرات مراقبة", "تركيب كاميرات مراقبة في الأحساء", "cctv-camera-installation-ahsa", "cctv",
      "c2", "📷", B + [CATEGORY_CAMERA],
      "تركيب كاميرات بزوايا تغطية وتغذية مستقرة وتخزين مناسب"),
    T("تركيب أنظمة إنذار", "تركيب أنظمة إنذار في الأحساء", "alarm-system-installation-ahsa", "alarm",
      "c3", "🔔", B,
      "تركيب إنذار اقتحام/حساس بما يناسب مداخل ومحيط المنزل"),
]

AUDIT_SERVICES = CREATE_TARGETS
