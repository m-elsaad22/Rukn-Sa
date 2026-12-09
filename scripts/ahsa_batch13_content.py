# -*- coding: utf-8 -*-
"""Ahsa batch-13 appliance HTML helpers.
H2: device → fault symptom → parts/diagnosis → technician visit → device FAQ.
"""
from __future__ import annotations

import re

from ahsa_batch13_rich_bodies import html_for
from ahsa_batch13_targets import PHONE_DISPLAY

BATCH13_H2 = [
    "الجهاز موضوع هذه الصيانة",
    "عَرَض العطل وكيف يظهر",
    "قطع الغيار والتشخيص الفني",
    "زيارة الفني في الموقع",
    "أسئلة شائعة عن أعطال هذا الجهاز",
]


def arabic_word_count(html: str) -> int:
    return len(re.findall(r"[؀-ۿ]+", re.sub(r"<[^>]+>", " ", html)))


def seo_title(title: str, emoji: str) -> str:
    return f"{title} {emoji} {PHONE_DISPLAY} الشركة المعتمدة"


def seo_description(focus: str, angle: str) -> str:
    return f"{focus} من ركن التطور: {angle} اتصل أو واتساب {PHONE_DISPLAY}."


def secondary_note(t: dict) -> str:
    return t.get("angle") or "جهاز منزلي بعد قراءة عرض العطل"


def build_html(t: dict) -> str:
    return html_for(t["key"])
