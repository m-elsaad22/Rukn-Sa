# -*- coding: utf-8 -*-
"""Ahsa batch-11 HTML helpers.

Carpentry H2: wood element → measure/detail → install/maintain → wood FAQ
Glass/aluminum H2: opening → profile/glass → safety → maintenance → opening FAQ
"""
from __future__ import annotations

import re

from ahsa_batch11_rich_bodies import html_for
from ahsa_batch11_targets import PHONE_DISPLAY

CARPENTRY_H2 = [
    "العنصر الخشبي المعني بهذه الخدمة",
    "القياس والتفصيل قبل القص والتركيب",
    "التركيب أو الصيانة الخاصة بهذا البند",
    "أسئلة شائعة عن تفصيل وتركيب هذا العنصر",
]

GLASS_H2 = [
    "الفتحة أو الواجهة موضوع هذه الخدمة",
    "نوع القطاع أو الزجاج المناسب",
    "اعتبارات الأمان عند التركيب",
    "صيانة البند بعد التركيب",
    "أسئلة شائعة عن القياس والواجهة والأمان",
]


def arabic_word_count(html: str) -> int:
    return len(re.findall(r"[؀-ۿ]+", re.sub(r"<[^>]+>", " ", html)))


def seo_title(title: str, emoji: str) -> str:
    return f"{title} {emoji} {PHONE_DISPLAY} الشركة المعتمدة"


def seo_description(focus: str, angle: str) -> str:
    return f"{focus} من ركن التطور: {angle} اتصل أو واتساب {PHONE_DISPLAY}."


def secondary_note(t: dict) -> str:
    return t.get("angle") or "نجارة أو ألمنيوم/زجاج بعد قياس"


def build_html(t: dict) -> str:
    return html_for(t["key"])
