# -*- coding: utf-8 -*-
"""Ahsa batch-8 electrical HTML helpers.
H2: safety → symptom/task → circuit/element → intervention limits → FAQ.
"""
from __future__ import annotations
import re
from ahsa_batch8_targets import CITY_AR, PHONE_DISPLAY, PHONE_E164, PHONE_WA
from ahsa_batch8_rich_bodies import html_for


def arabic_word_count(html: str) -> int:
    return len(re.findall(r"[؀-ۿ]+", re.sub(r"<[^>]+>", " ", html)))


def seo_title(title: str, emoji: str) -> str:
    return f"{title} {emoji} {PHONE_DISPLAY} الشركة المعتمدة"


def seo_description(focus: str, angle: str) -> str:
    return f"{focus} من ركن التطور: {angle} اتصل أو واتساب {PHONE_DISPLAY}."


def secondary_note(t: dict) -> str:
    return t.get("angle") or "خدمة كهرباء سكنية بعد معاينة"


def build_html(t: dict) -> str:
    return html_for(t["key"])
