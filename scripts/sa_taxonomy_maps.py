# -*- coding: utf-8 -*-
"""City + service inference maps for SA taxonomy linking."""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

# Prefer primary Riyadh term (3327) over duplicate 3635.
EXISTING_CITY_BY_SLUG_HINT: Dict[str, str] = {
    # slug suffix / alias -> Arabic city name (must match or be created)
    "riyadh": "الرياض",
    "riyadh-center": "الرياض",
    "west-riyadh": "الرياض",
    "north-riyadh": "الرياض",
    "east-riyadh": "الرياض",
    "south-riyadh": "الرياض",
    "jeddah": "جدة",
    "jeddah-center": "جدة",
    "north-jeddah": "جدة",
    "east-jeddah": "جدة",
    "south-jeddah": "جدة",
    "dammam": "الدمام",
    "khobar": "الخبر",
    "dhahran": "الظهران",
    "mecca": "مكة المكرمة",
    "makkah": "مكة المكرمة",
    "makkah-center": "مكة المكرمة",
    "makkah-neighborhoods": "مكة المكرمة",
    "medina": "المدينة المنورة",
    "madinah": "المدينة المنورة",
    "taif": "الطائف",
    "abha": "أبها",
    "jubail": "الجبيل",
    "yanbu": "ينبع",
    "hail": "حائل",
    "ahsa": "الأحساء",
    "al-ahsa": "الأحساء",
    "hofuf": "الأحساء",
    "mubarraz": "الأحساء",
    "jazan": "جازان",
    "jizan": "جازان",
    "khamis-mushait": "خميس مشيط",
    "buraidah": "بريدة",
    "tabuk": "تبوك",
    "qatif": "القطيف",
    "najran": "نجران",
    "khafji": "الخفجي",
    "dawadmi": "الدوادمي",
    "al-dawadmi": "الدوادمي",
    "al-baha": "الباحة",
    "bahah": "الباحة",
    "baha": "الباحة",
    "bisha": "بيشة",
    "unaizah": "عنيزة",
    "sakakah": "سكاكا",
    "sakaka": "سكاكا",
    "arar": "عرعر",
    "ras-tanura": "رأس تنورة",
    "al-kharj": "الخرج",
    "al-zulfi": "الزلفي",
    "shaqra": "شقراء",
    "al-majmaah": "المجمعة",
    "wadi-ad-dawasir": "وادي الدواسر",
    "al-aflaj": "الأفلاج",
    "muhayil-asir": "محايل عسير",
    "sarat-obaidah": "سراة عبيدة",
    "sabya": "صبيا",
    "abu-arish": "أبو عريش",
    "rafha": "رفحاء",
    "turaif": "طريف",
    "al-qurayyat": "القريات",
    "dumat-al-jandal": "دومة الجندل",
    "al-wajh": "الوجه",
    "duba": "ضباء",
    "hafar-al-batin": "حفر الباطن",
    "rabigh": "رابغ",
    "al-jumum": "الجموم",
    "badr": "بدر",
    "alula": "العلا",
    "al-mahd": "المهد",
    "al-hinakiyah": "الحناكية",
    "tathlith": "تثليث",
    "zahran-al-janoub": "ظهران الجنوب",
    "baljurashi": "بلجرشي",
    "al-makhwah": "المخواة",
    "ar-rass": "الرس",
    "al-bukayriyah": "البكيرية",
    "al-namas": "النماص",
    "tanuma": "تنومة",
    "an-nuayriyah": "النعيرية",
    "samtah": "صامطة",
    "al-mandaq": "المندق",
    "umluj": "أملج",
    "sharurah": "شرورة",
    "al-lith": "الليث",
    "al-qunfudhah": "القنفذة",
}

# Arabic title fragments -> city name (longest first applied)
AR_CITY_FRAGMENTS: List[Tuple[str, str]] = sorted(
    [
        ("مكة المكرمة", "مكة المكرمة"),
        ("المدينة المنورة", "المدينة المنورة"),
        ("خميس مشيط", "خميس مشيط"),
        ("حفر الباطن", "حفر الباطن"),
        ("وادي الدواسر", "وادي الدواسر"),
        ("ظهران الجنوب", "ظهران الجنوب"),
        ("دومة الجندل", "دومة الجندل"),
        ("سراة عبيدة", "سراة عبيدة"),
        ("محايل عسير", "محايل عسير"),
        ("أبو عريش", "أبو عريش"),
        ("رأس تنورة", "رأس تنورة"),
        ("الرياض", "الرياض"),
        ("بالرياض", "الرياض"),
        ("جدة", "جدة"),
        ("بجدة", "جدة"),
        ("الدمام", "الدمام"),
        ("بالدمام", "الدمام"),
        ("الخبر", "الخبر"),
        ("بالخبر", "الخبر"),
        ("الطائف", "الطائف"),
        ("بالطائف", "الطائف"),
        ("أبها", "أبها"),
        ("بأبها", "أبها"),
        ("الجبيل", "الجبيل"),
        ("بالجبيل", "الجبيل"),
        ("ينبع", "ينبع"),
        ("بينبع", "ينبع"),
        ("حائل", "حائل"),
        ("بحائل", "حائل"),
        ("الأحساء", "الأحساء"),
        ("بالأحساء", "الأحساء"),
        ("جازان", "جازان"),
        ("بجازان", "جازان"),
        ("بريدة", "بريدة"),
        ("ببريدة", "بريدة"),
        ("تبوك", "تبوك"),
        ("بتبوك", "تبوك"),
        ("القطيف", "القطيف"),
        ("نجران", "نجران"),
        ("بنجران", "نجران"),
        ("الخفجي", "الخفجي"),
        ("الدوادمي", "الدوادمي"),
        ("الباحة", "الباحة"),
        ("بالباحة", "الباحة"),
        ("بيشة", "بيشة"),
        ("ببيشة", "بيشة"),
        ("عنيزة", "عنيزة"),
        ("سكاكا", "سكاكا"),
        ("عرعر", "عرعر"),
        ("الخرج", "الخرج"),
        ("الزلفي", "الزلفي"),
        ("شقراء", "شقراء"),
        ("المجمعة", "المجمعة"),
        ("الأفلاج", "الأفلاج"),
        ("صبيا", "صبيا"),
        ("رفحاء", "رفحاء"),
        ("طريف", "طريف"),
        ("القريات", "القريات"),
        ("الوجه", "الوجه"),
        ("ضباء", "ضباء"),
        ("رابغ", "رابغ"),
        ("الجموم", "الجموم"),
        ("بدر", "بدر"),
        ("العلا", "العلا"),
        ("المهد", "المهد"),
        ("الحناكية", "الحناكية"),
        ("تثليث", "تثليث"),
        ("بلجرشي", "بلجرشي"),
        ("المخواة", "المخواة"),
        ("الرس", "الرس"),
        ("البكيرية", "البكيرية"),
        ("النماص", "النماص"),
        ("تنومة", "تنومة"),
        ("النعيرية", "النعيرية"),
        ("صامطة", "صامطة"),
        ("المندق", "المندق"),
        ("أملج", "أملج"),
        ("شرورة", "شرورة"),
        ("الليث", "الليث"),
        ("القنفذة", "القنفذة"),
        ("الظهران", "الظهران"),
        ("الهفوف", "الأحساء"),
        ("المبرز", "الأحساء"),
        ("مكة", "مكة المكرمة"),
    ],
    key=lambda x: len(x[0]),
    reverse=True,
)

CITY_DESCRIPTIONS: Dict[str, str] = {
    "بيشة": "مدينة بيشة في منطقة عسير بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "عنيزة": "مدينة عنيزة في منطقة القصيم بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "سكاكا": "مدينة سكاكا في منطقة الجوف بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "عرعر": "مدينة عرعر في منطقة الحدود الشمالية بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "الظهران": "مدينة الظهران في المنطقة الشرقية بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "رأس تنورة": "مدينة رأس تنورة في المنطقة الشرقية بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "الخرج": "محافظة الخرج في منطقة الرياض بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "الزلفي": "محافظة الزلفي في منطقة الرياض بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "شقراء": "محافظة شقراء في منطقة الرياض بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "المجمعة": "محافظة المجمعة في منطقة الرياض بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "وادي الدواسر": "محافظة وادي الدواسر في منطقة الرياض بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "الأفلاج": "محافظة الأفلاج في منطقة الرياض بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "محايل عسير": "محافظة محايل عسير في منطقة عسير بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "سراة عبيدة": "محافظة سراة عبيدة في منطقة عسير بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "صبيا": "محافظة صبيا في منطقة جازان بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "أبو عريش": "محافظة أبو عريش في منطقة جازان بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "رفحاء": "محافظة رفحاء في منطقة الحدود الشمالية بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "طريف": "محافظة طريف في منطقة الحدود الشمالية بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "القريات": "محافظة القريات في منطقة الجوف بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "دومة الجندل": "محافظة دومة الجندل في منطقة الجوف بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "الوجه": "محافظة الوجه في منطقة تبوك بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "ضباء": "محافظة ضباء في منطقة تبوك بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "حفر الباطن": "محافظة حفر الباطن في المنطقة الشرقية بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "رابغ": "محافظة رابغ في منطقة مكة المكرمة بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "الجموم": "محافظة الجموم في منطقة مكة المكرمة بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "بدر": "محافظة بدر في منطقة المدينة المنورة بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "العلا": "محافظة العلا في منطقة المدينة المنورة بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "المهد": "محافظة المهد في منطقة المدينة المنورة بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "الحناكية": "محافظة الحناكية في منطقة المدينة المنورة بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "تثليث": "محافظة تثليث في منطقة عسير بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "ظهران الجنوب": "محافظة ظهران الجنوب في منطقة عسير بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "بلجرشي": "محافظة بلجرشي في منطقة الباحة بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "المخواة": "محافظة المخواة في منطقة الباحة بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "الرس": "محافظة الرس في منطقة القصيم بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "البكيرية": "محافظة البكيرية في منطقة القصيم بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "النماص": "محافظة النماص في منطقة عسير بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "تنومة": "محافظة تنومة في منطقة عسير بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "النعيرية": "محافظة النعيرية في المنطقة الشرقية بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "صامطة": "محافظة صامطة في منطقة جازان بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "المندق": "محافظة المندق في منطقة الباحة بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "أملج": "محافظة أملج في منطقة تبوك بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "شرورة": "محافظة شرورة في منطقة نجران بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "الليث": "محافظة الليث في منطقة مكة المكرمة بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
    "القنفذة": "محافظة القنفذة في منطقة مكة المكرمة بالمملكة العربية السعودية — خدمات ركن التطور المحلية.",
}

# Canonical parent category IDs (existing)
PARENT = {
    "services": 2457,  # الخدمات (operational)
    "cleaning": 251,
    "pest": 83,
    "leak_insul": 2778,
    "maintenance": 2590,
    "install_finish": 2345,
    "restore_inspect": 2344,
    "moving": 2775,
    "landscape": 2776,
    "solar": 2779,
    "pools": 2364,
    "plumber": 193,
    "water_cooling": 2343,
    "home_maint": 2342,
}

# Existing leaf IDs by slug
LEAF = {
    "apartment-cleaning": 2756,
    "house-cleaning": 2754,
    "villa-cleaning": 2755,
    "tank-clean": 2654,
    "bed-bug-control": 2768,
    "cockroach-control": 2764,
    "rodent-control": 2765,
    "termite-control": 2644,
    "pigeons-repellent-installation": 2645,
    "water-leak-detection": 166,
    "roof-insulation": 2681,
    "bathroom-insulation": 2683,
    "kitchen-insulation": 2684,
    "tank-insulation": 2682,
    "thermal-insulation": 2685,
    "waterproofing": 2686,
    "soundproofing": 2687,
    "damp-mold-treatment": 2688,
    "central-air-conditioning-maintenance": 2659,
    "split-air-conditioner-maintenance": 2660,
    "electrical-maintenance": 2592,
    "plumbing-maintenance": 2594,
    "general-maintenance-ar": 2588,
    "maintenance-bulding-ar": 2370,
    "oven-maintenance": 2665,
    "electrical-appliance-maintenance": 2667,
    "security-camera-maintenance": 2663,
    "swimming-pool-maintenance": 2661,
    "interior-painting": 2721,
    "exterior-painting": 2722,
    "design-execution-of-decorations": 2723,
    "gypsum-board-installation": 2650,
    "gypsum-ceiling-false-ceiling-installation": 2706,
    "kitchen-installation": 2712,
    "parquet-wood-flooring-installation": 2701,
    "wallpaper-installation": 2707,
    "bathroom-restoration": 2690,
    "kitchen-renovations": 2691,
    "old-house-restoration": 2693,
    "building-restoration-maintenance": 2692,
    "ceiling-wall-crack-repairs": 2695,
    "pre-purchase-villa-building-inspection": 2694,
    "sewer-drainage": 900,
    "sewer-pumping": 2696,
    "water-tank-lining-maintenance": 2689,
    "landscaping": 2164,
    "artificial-turf-installation": 2731,
    "artificial-waterfall-installation": 2737,
    "automatic-irrigation-system-installation": 2730,
    "modern-irrigation-system-installation": 2729,
    "awnings-shades-installation": 2739,
    "garden-seating-area-creation": 2733,
    "pergola-installation": 2734,
    "wooden-arbor-installation": 2735,
}

# stem -> list of category IDs (parents + leaves). Keep 2457 separate (always added).
# Values are additional cats beyond الخدمات.
STEM_CATS: Dict[str, List[int]] = {}


def _add(stem: str, *ids: int) -> None:
    STEM_CATS[stem] = list(dict.fromkeys(ids))


# --- Cleaning family ---
for s in [
    "home-cleaning",
    "house-cleaning",
    "deep-cleaning",
    "deep-home-cleaning",
    "en-home-cleaning",
]:
    _add(s, PARENT["cleaning"], LEAF["house-cleaning"])
_add("villa-cleaning", PARENT["cleaning"], LEAF["villa-cleaning"])
_add("apartment-cleaning", PARENT["cleaning"], LEAF["apartment-cleaning"])
_add("apartment-cleaning-in", PARENT["cleaning"], LEAF["apartment-cleaning"])
_add("house-cleaning-in", PARENT["cleaning"], LEAF["house-cleaning"])
_add("water-tank-cleaning", PARENT["cleaning"], LEAF["tank-clean"])
_add("diesel-tank-cleaning", PARENT["cleaning"], LEAF["tank-clean"])
_add("water-tank-disinfection", PARENT["cleaning"], LEAF["tank-clean"])
for s in [
    "office-cleaning",
    "glass-facade-cleaning",
    "stone-facade-cleaning",
    "building-facade-cleaning",
    "carpet-cleaning",
    "moquette-cleaning",
    "mattress-cleaning",
    "curtain-cleaning",
    "curtains-mattress-cleaning",
    "kitchen-cleaning",
    "bathroom-cleaning",
    "kitchen-bathroom-cleaning",
    "school-nursery-cleaning",
    "hospital-clinic-cleaning",
    "mall-cleaning",
    "garage-cleaning",
    "palace-cleaning",
    "building-cleaning",
    "majlis-cleaning",
    "marble-polishing",
    "duct-cleaning",
    "chimney-cleaning",
    "sofa-cleaning",
    "sofa-steam-cleaning",
    "steam-cleaning",
    "post-construction-cleaning",
    "move-in-out-apartment-cleaning",
    "garden-cleaning",
    "ac-cleaning",
    "split-ac-washing",
    "chlorine-disinfection",
    "steam-disinfection",
    "ozone-disinfection",
    "post-pest-home-disinfection",
    "tnzyf-wtaqym",
]:
    _add(s, PARENT["cleaning"])
# pool-cleaning + ac-cleaning-washing get CREATE_CATS leaves (+ parents) in linker

# Arabic transliterated cleaning (Riyadh)
for s in [
    "tanzif-sijjad-wamaukit-bilriyadh",
    "sharikat-tanzif-kanab-bilbukhar-bilriyadh",
    "tanzif-shamil-lilmanazil-bilriyadh",
    "tanzif-manazil-bilriyadh-maa-altaqim",
    "asaar-tanzif-almanazil-bilriyadh",
    "afdal-sharikat-tanzif-manazil-bilriyadh",
    "home-cleaning-al-baha-2026",
]:
    _add(s, PARENT["cleaning"], LEAF["house-cleaning"])
_add("tanzif-filla-fakhira-bilriyadh", PARENT["cleaning"], LEAF["villa-cleaning"])
_add("sharikat-tanzif-filla-bilriyadh", PARENT["cleaning"], LEAF["villa-cleaning"])

# --- Pest ---
_add("pest-control", PARENT["pest"])
_add("home-pest-control", PARENT["pest"])
_add("villa-pest-control", PARENT["pest"])
_add("kitchen-pest-control", PARENT["pest"])
_add("garden-pest-control", PARENT["pest"])
_add("warehouse-pest-control", PARENT["pest"])
_add("pesticide-spraying", PARENT["pest"])
_add("mkafhh-alhshrat", PARENT["pest"])
_add("rodent-control", PARENT["pest"], LEAF["rodent-control"])
_add("bed-bug-control", PARENT["pest"], LEAF["bed-bug-control"])
_add("cockroach-control", PARENT["pest"], LEAF["cockroach-control"])
_add("termite-control", PARENT["pest"], LEAF["termite-control"])
_add("ant-control", PARENT["pest"])
_add("mosquito-fly-control", PARENT["pest"])
_add("snake-control", PARENT["pest"])
_add("lizard-control", PARENT["pest"])
_add("scorpion-control", PARENT["pest"])
_add("bird-control", PARENT["pest"])
_add("flying-pest-control", PARENT["pest"])
_add("crawling-pest-control", PARENT["pest"])
_add("flea-control", PARENT["pest"])
_add("spider-crawling-pest-control", PARENT["pest"])
_add("pigeon-spikes-installation", PARENT["pest"], LEAF["pigeons-repellent-installation"])
_add("pigeon-repellent-installation", PARENT["pest"], LEAF["pigeons-repellent-installation"])
_add("pigeon-net-installation", PARENT["pest"], LEAF["pigeons-repellent-installation"])
_add("pigeon-bird-control", PARENT["pest"], LEAF["pigeons-repellent-installation"])
_add("bird-sound-device", PARENT["pest"])

# --- Leak / insulation ---
for s in [
    "water-leak-detection",
    "water-pipe-leak-detection",
    "gas-leak-detection",
    "ac-leak-detection",
    "cooling-fault-detection",
    "kshf-tsrbat-almyah",
    "mta-thtaj-lfhs-altsrbat",
    "en-water-leak-detection",
]:
    _add(s, PARENT["leak_insul"], LEAF["water-leak-detection"])
# directional / neighborhood stems that failed city split keep full slug as stem sometimes
for s in [
    "water-leak-detection-north",
    "water-leak-detection-east",
    "water-leak-detection-south",
    "water-leak-detection-west",
]:
    _add(s, PARENT["leak_insul"], LEAF["water-leak-detection"])

_add("roof-insulation", PARENT["leak_insul"], LEAF["roof-insulation"])
_add("en-roof-waterproofing", PARENT["leak_insul"], LEAF["waterproofing"])
_add("azl-alasth", PARENT["leak_insul"], LEAF["roof-insulation"])
_add("bathroom-insulation", PARENT["leak_insul"], LEAF["bathroom-insulation"])
_add("kitchen-insulation", PARENT["leak_insul"], LEAF["kitchen-insulation"])
_add("tank-insulation", PARENT["leak_insul"], LEAF["tank-insulation"])
_add("thermal-insulation", PARENT["leak_insul"], LEAF["thermal-insulation"])
_add("waterproofing", PARENT["leak_insul"], LEAF["waterproofing"])
_add("soundproofing", PARENT["leak_insul"], LEAF["soundproofing"])
_add("humidity-treatment", PARENT["leak_insul"], LEAF["damp-mold-treatment"])
_add("damp-mold-treatment", PARENT["leak_insul"], LEAF["damp-mold-treatment"])
# Ahsa batch1 leak/treatment stems (24095–24101)
for s in [
    "non-destructive-water-leak-detection",
    "water-tank-leak-detection",
    "pool-leak-detection",
    "bathroom-leak-detection",
    "water-leak-treatment",
]:
    _add(s, PARENT["leak_insul"], LEAF["water-leak-detection"])
_add(
    "roof-leak-detection",
    PARENT["leak_insul"],
    LEAF["water-leak-detection"],
    LEAF["roof-insulation"],
)
_add(
    "wall-moisture-treatment",
    PARENT["leak_insul"],
    LEAF["water-leak-detection"],
    LEAF["damp-mold-treatment"],
)

# --- Maintenance / AC / appliances ---
_add("split-ac-maintenance", PARENT["maintenance"], LEAF["split-air-conditioner-maintenance"])
_add("central-ac-maintenance", PARENT["maintenance"], LEAF["central-air-conditioning-maintenance"])
_add("ac-duct-maintenance", PARENT["maintenance"], LEAF["central-air-conditioning-maintenance"])
_add("ac-periodic-maintenance-contracts", PARENT["maintenance"], LEAF["split-air-conditioner-maintenance"])
_add("ac-freon-refill", PARENT["maintenance"], LEAF["split-air-conditioner-maintenance"])
_add("ac-tech", PARENT["maintenance"], LEAF["split-air-conditioner-maintenance"])
_add("syanh-altkyyf", PARENT["maintenance"], LEAF["split-air-conditioner-maintenance"])
_add("oven-maintenance", PARENT["maintenance"], LEAF["oven-maintenance"])
_add("stove-maintenance", PARENT["maintenance"], LEAF["oven-maintenance"])
_add("fridge-maintenance", PARENT["maintenance"], LEAF["electrical-appliance-maintenance"])
_add("washer-maintenance", PARENT["maintenance"], LEAF["electrical-appliance-maintenance"])
_add("dryer-maintenance", PARENT["maintenance"], LEAF["electrical-appliance-maintenance"])
_add("microwave-maintenance", PARENT["maintenance"], LEAF["electrical-appliance-maintenance"])
_add("vacuum-maintenance", PARENT["maintenance"], LEAF["electrical-appliance-maintenance"])
_add("appliance-maintenance", PARENT["maintenance"], LEAF["electrical-appliance-maintenance"])
_add("commercial-refrigeration-maintenance", PARENT["maintenance"], LEAF["electrical-appliance-maintenance"])
_add("water-cooler-maintenance", PARENT["maintenance"], LEAF["electrical-appliance-maintenance"])
_add("elevator-maintenance", PARENT["maintenance"], LEAF["general-maintenance-ar"])
_add("automatic-doors-maintenance", PARENT["maintenance"], LEAF["general-maintenance-ar"])
_add("building-maintenance", PARENT["maintenance"], LEAF["maintenance-bulding-ar"])
_add("general-maintenance", PARENT["maintenance"], LEAF["general-maintenance-ar"])
_add("ahmyh-alsyanh-aldwryh", PARENT["maintenance"], LEAF["general-maintenance-ar"])
_add("cctv-maintenance", PARENT["maintenance"], LEAF["security-camera-maintenance"])
_add("cctv-tech", PARENT["maintenance"], LEAF["security-camera-maintenance"])
_add("post-leak-repaint-maintenance", PARENT["maintenance"], PARENT["install_finish"])

# Electrical
for s in [
    "home-electrician",
    "home-electrician-elec",
    "home-electrician-foundation",
    "home-electrical-technician",
    "best-home-electrician",
    "emergency-electrician",
    "home-electrician-24h",
    "24h-emergency-electrician",
    "electrical-fault-detection",
    "electrical-fault-repair-tech",
    "electrical-maintenance",
    "electric-panel-maintenance",
    "electrical-short-repair",
    "electrical-short-detection",
    "new-electrical-wiring",
    "electrical-wiring-extension",
    "power-cable-extension",
    "building-electrical-extension",
    "distribution-board-installation",
    "underground-cable-repair",
    "home-lighting-systems",
    "indoor-outdoor-lighting-installation",
    "lighting-install-maintenance-electrician",
    "led-lighting-electrician",
    "chandelier-installation-tech",
    "switches-outlets-technician",
    "outdoor-floodlight-tech",
    "breaker-repair-technician",
    "home-panel-maintenance-tech",
    "generator-install-maintenance",
    "electrical-protection-systems",
    "building-facility-electrical-maintenance",
    "home-villa-electrical-maintenance",
    "home-electrical-installation",
]:
    _add(s, PARENT["maintenance"], LEAF["electrical-maintenance"])

# Plumbing
for s in [
    "home-plumber",
    "home-plumber-elec",
    "plumbing-maintenance",
    "plumbing-fault-repair",
    "drainage-pipe-maintenance",
    "water-pump-maintenance",
    "water-heater-maintenance",
    "water-heater-installation",
    "central-heater-installation-maintenance",
    "water-pumps",
    "sanitary-fixtures-installation",
    "sbakh-wsyanh-aamh",
    "new-building-electrical-plumbing",
]:
    _add(s, PARENT["plumber"], PARENT["maintenance"], LEAF["plumbing-maintenance"])
_add(
    "drain-unclogging",
    PARENT["plumber"],
    PARENT["maintenance"],
    PARENT["restore_inspect"],
    LEAF["plumbing-maintenance"],
    LEAF["sewer-drainage"],
)
_add("septic-tank-emptying", PARENT["restore_inspect"], LEAF["sewer-pumping"])

# --- Painting / finishing ---
_add("interior-painting", PARENT["install_finish"], LEAF["interior-painting"])
_add("exterior-painting", PARENT["install_finish"], LEAF["exterior-painting"])
_add("exterior-facade-painting", PARENT["install_finish"], LEAF["exterior-painting"])
_add("apartment-painting", PARENT["install_finish"], LEAF["interior-painting"])
_add("office-painting", PARENT["install_finish"], LEAF["interior-painting"])
_add("villa-painting", PARENT["install_finish"], LEAF["interior-painting"])
_add("premium-paint-finishing", PARENT["install_finish"], LEAF["interior-painting"])
_add("decorative-wall-effects", PARENT["install_finish"], LEAF["design-execution-of-decorations"])
_add("wood-doors-windows-painting", PARENT["install_finish"], LEAF["interior-painting"])
_add("electric-spray-painting", PARENT["install_finish"], LEAF["exterior-painting"])
_add("painter", PARENT["install_finish"], LEAF["interior-painting"])
_add("roof-insulation-painting", PARENT["install_finish"], PARENT["leak_insul"], LEAF["roof-insulation"])
_add("new-villa-finishing-painting", PARENT["install_finish"], LEAF["interior-painting"])
_add("paint-removal-surface-prep", PARENT["install_finish"])
_add("decor-design", PARENT["install_finish"], LEAF["design-execution-of-decorations"])
_add("wallpaper-installation", PARENT["install_finish"], LEAF["wallpaper-installation"])
_add("wallpaper", PARENT["install_finish"], LEAF["wallpaper-installation"])
_add("gypsum-board", PARENT["install_finish"], LEAF["gypsum-board-installation"])
_add("gypsum-board-decor", PARENT["install_finish"], LEAF["gypsum-board-installation"])
_add("gypsum-tech", PARENT["install_finish"], LEAF["gypsum-board-installation"])
_add("false-ceiling", PARENT["install_finish"], LEAF["gypsum-ceiling-false-ceiling-installation"])
_add("suspended-ceiling", PARENT["install_finish"], LEAF["gypsum-ceiling-false-ceiling-installation"])
_add("kitchen-installation", PARENT["install_finish"], LEAF["kitchen-installation"])
_add("parquet", PARENT["install_finish"], LEAF["parquet-wood-flooring-installation"])
_add("vinyl-flooring", PARENT["install_finish"], LEAF["parquet-wood-flooring-installation"])
_add("floor-carpeting", PARENT["install_finish"])
_add("ceramic-porcelain", PARENT["install_finish"])
_add("marble-granite", PARENT["install_finish"])
_add("stone", PARENT["install_finish"])
_add("plastering", PARENT["install_finish"])
_add("brickwork", PARENT["install_finish"])
_add("interlock", PARENT["install_finish"])
_add("doors-installation", PARENT["install_finish"])
_add("windows-installation", PARENT["install_finish"])
_add("glass-aluminium-partitions", PARENT["install_finish"])
_add("glass-alumetal", PARENT["install_finish"])
_add("blacksmith-doors-windows", PARENT["install_finish"])
_add("carpenter", PARENT["install_finish"])
_add("furniture-assembly", PARENT["install_finish"])
_add("wall-foam", PARENT["install_finish"])
_add("wall-fountain", PARENT["install_finish"])
_add("kerbstone", PARENT["install_finish"])

# AC install
for s in [
    "window-ac-installation",
    "split-ac-installation",
    "new-central-ac-installation",
    "solar-ac-installation",
    "ac-relocation-installation",
]:
    _add(s, PARENT["maintenance"], PARENT["install_finish"])

# Restore / inspect
_add("bathroom-renovation", PARENT["restore_inspect"], LEAF["bathroom-restoration"])
_add("kitchen-renovation", PARENT["restore_inspect"], LEAF["kitchen-renovations"])
_add("old-house-renovation", PARENT["restore_inspect"], LEAF["old-house-restoration"])
_add("building-renovation", PARENT["restore_inspect"], LEAF["building-restoration-maintenance"])
_add("crack-repair", PARENT["restore_inspect"], LEAF["ceiling-wall-crack-repairs"])
_add("villa-inspection", PARENT["restore_inspect"], LEAF["pre-purchase-villa-building-inspection"])
_add("tank-lining-maintenance", PARENT["restore_inspect"], LEAF["water-tank-lining-maintenance"])
_add("annex-building", PARENT["restore_inspect"])
_add("outdoor-kitchens", PARENT["restore_inspect"])
_add("outdoor-majlis", PARENT["restore_inspect"])
_add("outdoor-bathrooms", PARENT["restore_inspect"])
_add("majlis-building", PARENT["restore_inspect"])
_add("block-fences", PARENT["restore_inspect"])
_add("stone-pathway", PARENT["restore_inspect"])

# Moving / shipping
for s in [
    "furniture-moving-packaging",
    "furniture-packaging",
    "furniture-storage",
    "indoor-moving",
    "outdoor-moving",
    "piano-moving",
    "furniture-shipping",
    "car-shipping",
    "shipping-offices",
    "express-parcel-shipping",
    "air-freight",
    "land-freight",
    "sea-freight",
    "domestic-shipping",
    "cargo-shipping",
]:
    _add(s, PARENT["moving"])

# Landscape
_add("landscaping", PARENT["landscape"], LEAF["landscaping"])
_add("artificial-grass", PARENT["landscape"], LEAF["artificial-turf-installation"])
_add("artificial-grass-grdn", PARENT["landscape"], LEAF["artificial-turf-installation"])
_add("grass-wall", PARENT["landscape"], LEAF["artificial-turf-installation"])
_add("wall-grass", PARENT["landscape"], LEAF["artificial-turf-installation"])
_add("artificial-waterfall", PARENT["landscape"], LEAF["artificial-waterfall-installation"])
_add("automatic-irrigation", PARENT["landscape"], LEAF["automatic-irrigation-system-installation"])
_add("modern-irrigation", PARENT["landscape"], LEAF["modern-irrigation-system-installation"])
_add("pergola-installation", PARENT["landscape"], LEAF["pergola-installation"])
_add("wooden-arbor-installation", PARENT["landscape"], LEAF["wooden-arbor-installation"])
_add("garden-seating", PARENT["landscape"], LEAF["garden-seating-area-creation"])
_add("shades-sails", PARENT["landscape"], LEAF["awnings-shades-installation"])
_add("natural-grass-cutting", PARENT["landscape"], LEAF["landscaping"])
_add("indoor-garden-design", PARENT["landscape"], LEAF["landscaping"])
_add("roof-garden-design", PARENT["landscape"], LEAF["landscaping"])
_add("palm-tree-planting", PARENT["landscape"], LEAF["landscaping"])

# Solar / water
_add("solar-systems-installation", PARENT["solar"])
_add("solar-water-heaters", PARENT["solar"], PARENT["water_cooling"])
_add("ro-plants", PARENT["water_cooling"])
_add("water-filters", PARENT["water_cooling"])
_add("air-purification", PARENT["water_cooling"])
_add("tank-water-chiller", PARENT["water_cooling"])
_add("kitchen-hoods", PARENT["install_finish"])

# Pools (leaves may be created for pool-cleaning)
_add("pool-maintenance", PARENT["pools"], PARENT["maintenance"], LEAF["swimming-pool-maintenance"])
_add("ac-cleaning-washing", PARENT["cleaning"], PARENT["maintenance"])
_add("pool-cleaning", PARENT["pools"], PARENT["cleaning"])

# AV / satellite
for s in ["sat-dish-tech", "satellite-tech", "home-audio-tech"]:
    _add(s, PARENT["maintenance"], PARENT["install_finish"])

# nsayh guide
_add("nsayh-llanayh-balmnzl", PARENT["cleaning"], PARENT["maintenance"])

# Categories to CREATE when missing (slug -> name, parent, description)
# Only for high-value stems with no good existing leaf.
CREATE_CATS: Dict[str, Tuple[str, int, str]] = {
    "office-cleaning": (
        "تنظيف مكاتب",
        PARENT["cleaning"],
        "خدمة تنظيف المكاتب والشركات تشمل تنظيف المكاتب، الأرضيات، الزجاج، ودورات المياه بأساليب مهنية تناسب بيئة العمل.",
    ),
    "carpet-cleaning": (
        "تنظيف سجاد وموكيت",
        PARENT["cleaning"],
        "خدمة تنظيف السجاد والموكيت بالبخار والمواد الآمنة لإزالة البقع والروائح واستعادة مظهر المفروشات.",
    ),
    "ac-cleaning-washing": (
        "غسيل وتنظيف المكيفات",
        PARENT["maintenance"],
        "خدمة غسيل وتنظيف وحدات التكييف الداخلية والخارجية لتحسين التبريد وتقليل استهلاك الطاقة.",
    ),
    "pool-cleaning": (
        "تنظيف مسابح",
        PARENT["pools"],
        "خدمة تنظيف المسابح وتعقيم المياه وصيانة نظافة الحوض والمعدات لبيئة سباحة آمنة.",
    ),
    "marble-polishing": (
        "جلي وتلميع رخام",
        PARENT["cleaning"],
        "خدمة جلي وتلميع الرخام والأحجار لإعادة اللمعان وإزالة الخدوش والبقع من الأرضيات.",
    ),
    "home-electrician": (
        "كهربائي منازل",
        PARENT["maintenance"],
        "خدمات كهربائي منازل تشمل إصلاح الأعطال والتمديدات والإنارة ولوحات التوزيع بأمان وسرعة.",
    ),
    "furniture-moving-packaging": (
        "نقل عفش وتغليف",
        PARENT["moving"],
        "خدمة نقل العفش مع التغليف المحكم والترتيب والنقل الآمن للمنازل والمكاتب داخل المملكة.",
    ),
    "ant-control": (
        "مكافحة النمل",
        PARENT["pest"],
        "خدمة مكافحة النمل بأنواعه باستخدام مبيدات آمنة وخطط معالجة تمنع عودة الإصابة.",
    ),
    "mosquito-fly-control": (
        "مكافحة البعوض والذباب",
        PARENT["pest"],
        "خدمة مكافحة البعوض والذباب لحماية المنازل والحدائق من الحشرات الطائرة والناقلة للأمراض.",
    ),
    "snake-control": (
        "مكافحة الثعابين",
        PARENT["pest"],
        "خدمة مكافحة الثعابين وإبعاد الزواحف الخطرة عن المنازل والمزارع بطرق آمنة ومتخصصة.",
    ),
}


def slugify_ar_city(name: str) -> str:
    """Stable ASCII slug for new city terms."""
    # Prefer reverse lookup from EXISTING_CITY_BY_SLUG_HINT
    for slug, ar in EXISTING_CITY_BY_SLUG_HINT.items():
        if ar == name and "-" not in slug.replace("al-", "x"):
            # skip neighborhood aliases
            if slug in {
                "riyadh",
                "jeddah",
                "dammam",
                "khobar",
                "mecca",
                "medina",
                "taif",
                "abha",
                "jubail",
                "yanbu",
                "hail",
                "ahsa",
                "jazan",
                "khamis-mushait",
                "buraidah",
                "tabuk",
                "qatif",
                "najran",
                "khafji",
                "dawadmi",
                "al-baha",
                "bisha",
                "unaizah",
                "sakakah",
                "arar",
                "ras-tanura",
                "al-kharj",
                "al-zulfi",
                "shaqra",
                "al-majmaah",
                "wadi-ad-dawasir",
                "al-aflaj",
                "muhayil-asir",
                "sarat-obaidah",
                "sabya",
                "abu-arish",
                "rafha",
                "turaif",
                "al-qurayyat",
                "dumat-al-jandal",
                "al-wajh",
                "duba",
                "hafar-al-batin",
                "rabigh",
                "al-jumum",
                "badr",
                "alula",
                "al-mahd",
                "al-hinakiyah",
                "tathlith",
                "zahran-al-janoub",
                "baljurashi",
                "al-makhwah",
                "ar-rass",
                "al-bukayriyah",
                "al-namas",
                "tanuma",
                "an-nuayriyah",
                "samtah",
                "al-mandaq",
                "umluj",
                "sharurah",
                "al-lith",
                "al-qunfudhah",
                "dhahran",
            }:
                return slug
    # fallback: use a known mapping table
    FALLBACK = {
        "بيشة": "bisha",
        "عنيزة": "unaizah",
        "سكاكا": "sakakah",
        "عرعر": "arar",
        "الظهران": "dhahran",
        "رأس تنورة": "ras-tanura",
        "الخرج": "al-kharj",
        "الزلفي": "al-zulfi",
        "شقراء": "shaqra",
        "المجمعة": "al-majmaah",
        "وادي الدواسر": "wadi-ad-dawasir",
        "الأفلاج": "al-aflaj",
        "محايل عسير": "muhayil-asir",
        "سراة عبيدة": "sarat-obaidah",
        "صبيا": "sabya",
        "أبو عريش": "abu-arish",
        "رفحاء": "rafha",
        "طريف": "turaif",
        "القريات": "al-qurayyat",
        "دومة الجندل": "dumat-al-jandal",
        "الوجه": "al-wajh",
        "ضباء": "duba",
        "حفر الباطن": "hafar-al-batin",
        "رابغ": "rabigh",
        "الجموم": "al-jumum",
        "بدر": "badr",
        "العلا": "alula",
        "المهد": "al-mahd",
        "الحناكية": "al-hinakiyah",
        "تثليث": "tathlith",
        "ظهران الجنوب": "zahran-al-janoub",
        "بلجرشي": "baljurashi",
        "المخواة": "al-makhwah",
        "الرس": "ar-rass",
        "البكيرية": "al-bukayriyah",
        "النماص": "al-namas",
        "تنومة": "tanuma",
        "النعيرية": "an-nuayriyah",
        "صامطة": "samtah",
        "المندق": "al-mandaq",
        "أملج": "umluj",
        "شرورة": "sharurah",
        "الليث": "al-lith",
        "القنفذة": "al-qunfudhah",
    }
    return FALLBACK.get(name, name)


def _arabic_letter(ch: str) -> bool:
    return "\u0600" <= ch <= "\u06FF"


def _standalone_ar_fragment(text: str, frag: str) -> bool:
    """True if frag appears in text not as a substring of a longer Arabic word."""
    start = 0
    while True:
        i = text.find(frag, start)
        if i < 0:
            return False
        before = text[i - 1] if i > 0 else ""
        after = text[i + len(frag)] if i + len(frag) < len(text) else ""
        if (not before or not _arabic_letter(before)) and (
            not after or not _arabic_letter(after)
        ):
            return True
        start = i + 1


def parse_city_and_stem(slug: str, title: str) -> Tuple[Optional[str], str, str]:
    """
    Returns (city_arabic|None, service_stem, note).
    """
    slug = (slug or "").strip().lower()
    title = title or ""

    # National / guide slugs first (avoid false title hits like العلا inside العلامات)
    national_slugs = (
        "ahmyh-",
        "mta-thtaj",
        "nsayh-",
        "sbakh-wsyanh",
        "mkafhh-alhshrat",
        "tnzyf-wtaqym",
        "syanh-altkyyf",
        "azl-alasth",
        "kshf-tsrbat-almyah",
    )
    if any(slug.startswith(x) or x in slug for x in national_slugs):
        # still allow explicit city in title with prepositions
        for prefix in ("في ", "ب", "بال"):
            for frag, city in AR_CITY_FRAGMENTS:
                needle = prefix + frag if not frag.startswith("ال") or prefix != "بال" else "بال" + frag[2:]
                # simpler: require "في {city}" or "ب{city}" / "بال{city}"
                pass
        for frag, city in AR_CITY_FRAGMENTS:
            if f"في {frag}" in title or f"ب{frag}" in title or f"بال{frag}" in title:
                return city, slug, f"national+title:{frag}"
        return None, slug, "unclear-city-national"

    # longest slug suffix match
    suffixes = sorted(EXISTING_CITY_BY_SLUG_HINT.keys(), key=len, reverse=True)
    for suf in suffixes:
        if slug.endswith("-" + suf):
            return EXISTING_CITY_BY_SLUG_HINT[suf], slug[: -(len(suf) + 1)], f"slug:{suf}"
        if slug == suf:
            return EXISTING_CITY_BY_SLUG_HINT[suf], "", f"slug-only:{suf}"

    # Prefer prepositional city mentions in title
    for frag, city in AR_CITY_FRAGMENTS:
        if f"في {frag}" in title or f"ب{frag}" in title or f"بال{frag}" in title:
            return city, slug, f"title-prep:{frag}"

    # Arabic title standalone fragment (not substring of another word)
    for frag, city in AR_CITY_FRAGMENTS:
        if _standalone_ar_fragment(title, frag):
            return city, slug, f"title:{frag}"

    return None, slug, "unclear-city"
