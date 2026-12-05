# -*- coding: utf-8 -*-
"""Ahsa batch-12 outdoor HTML helpers.
H2: outdoor space/purpose → system → install → seasonal maintenance → outdoor FAQ.
"""
from __future__ import annotations

import re

from ahsa_batch12_rich_bodies import html_for
from ahsa_batch12_targets import PHONE_DISPLAY

BATCH12_H2 = [
    "الفراغ والغرض لهذه الخدمة",
    "النظام المناسب لهذا البند",
    "التركيب على أرض الواقع",
    "صيانة موسمية بعد التسليم",
    "أسئلة شائعة خارجية لهذه الخدمة",
]


def arabic_word_count(html: str) -> int:
    return len(re.findall(r"[؀-ۿ]+", re.sub(r"<[^>]+>", " ", html)))


def seo_title(title: str, emoji: str) -> str:
    return f"{title} {emoji} {PHONE_DISPLAY} الشركة المعتمدة"


def seo_description(focus: str, angle: str) -> str:
    return f"{focus} من ركن التطور: {angle} اتصل أو واتساب {PHONE_DISPLAY}."


def secondary_note(t: dict) -> str:
    return t.get("angle") or "فراغ خارجي بعد تحديد الغرض"


def build_html(t: dict) -> str:
    return html_for(t["key"])
