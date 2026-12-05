# -*- coding: utf-8 -*-
"""Phase 1: audit Ahsa batch-11 carpentry then aluminum/glass services."""
from __future__ import annotations

import csv
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ahsa_batch11_targets import AUDIT_SERVICES, CITY_AR
from ahsa_batch11_wp import confirm_user, get_by_slug, search_posts

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports" / "ahsa-batch11"
STORE_DOCS = Path(
    os.environ.get(
        "AHSA_STORE_DOCS",
        "/cursor/stores/bc-64c23f33-0042-4da8-b945-442fb8d0b9d8/docs",
    )
)
AHSA = ("أحساء", "احساء", "ahsa", "Ahsa", "الأحساء")
FAMILY = (
    "نجار",
    "خشب",
    "أبواب",
    "شبابيك",
    "ألمنيوم",
    "الومنيوم",
    "زجاج",
    "سكوريت",
    "فواصل",
    "خزائن",
    "دواليب",
    "مطابخ",
    "أثاث",
    "حداد",
    "أوتوماتيك",
    "carpenter",
    "wood",
    "door",
    "window",
    "glass",
    "alum",
    "cabinet",
    "wardrobe",
    "kitchen-installation",
    "blacksmith",
    "tempered",
    "partition",
)


def title_of(p):
    t = p.get("title") or {}
    return (t.get("raw") or t.get("rendered") or "").strip()


def is_ahsa(p):
    return any(m in title_of(p) + " " + (p.get("slug") or "") for m in AHSA)


def is_family(p):
    blob = (title_of(p) + " " + (p.get("slug") or "")).lower()
    return any(m.lower() in blob for m in FAMILY)


def intent_hits(service):
    seen = {}
    q = f"{service} {CITY_AR}"
    print(f"  search: {q}", flush=True)
    for p in search_posts(q):
        if not (is_ahsa(p) and is_family(p)):
            continue
        tit = title_of(p)
        # skip other batches / adjacent intents
        if any(
            x in tit
            for x in (
                "كشف تسربات",
                "عزل ",
                "تنظيف ",
                "تسليك",
                "صيانة مكيف",
                "سباكة",
                "مكافحة",
                "كهرب",
                "نقل عفش",
                "تغليف",
                "دهان أبواب",
                "عزل صوت",
                "ترميم ",
                "جلي ",
            )
        ):
            continue
        seen[p["id"]] = p
    return list(seen.values())


def decide(row):
    service, slug = row["service"], row["slug"]
    by_slug = get_by_slug(slug)
    hits = intent_hits(service)
    strong = []
    stem = slug.replace("-ahsa", "")
    title_stem = row["title"].replace(" في الأحساء", "")
    for p in hits:
        tit, sp = title_of(p), p.get("slug") or ""
        if service in tit or stem in sp or title_stem in tit:
            strong.append(p)
    if by_slug and by_slug.get("status") in ("draft", "publish", "pending", "private"):
        return {
            "service": service,
            "exists": "yes",
            "post_id": str(by_slug["id"]),
            "decision": "skip_existing_slug",
            "existing_status": by_slug.get("status"),
            "existing_slug": by_slug.get("slug"),
            "existing_title": title_of(by_slug),
            "focus_keyword": row["focus"],
            "proposed_slug": slug,
            "match_reason": "Proposed slug already occupied",
            "notes": "",
        }
    if strong:
        p = strong[0]
        return {
            "service": service,
            "exists": "yes",
            "post_id": str(p["id"]),
            "decision": "skip_duplicate_intent",
            "existing_status": p.get("status"),
            "existing_slug": p.get("slug"),
            "existing_title": title_of(p),
            "focus_keyword": row["focus"],
            "proposed_slug": slug,
            "match_reason": "Existing Ahsa post covers same search intent",
            "notes": "",
        }
    return {
        "service": service,
        "exists": "no",
        "post_id": "",
        "decision": "create_draft",
        "existing_status": "",
        "existing_slug": "",
        "existing_title": "",
        "focus_keyword": row["focus"],
        "proposed_slug": slug,
        "match_reason": "",
        "notes": "Missing Ahsa carpentry/glass page; draft only ≥1500 words.",
    }


def main():
    me = confirm_user()
    print("Auth", me.get("slug"), flush=True)
    REPORTS.mkdir(parents=True, exist_ok=True)
    STORE_DOCS.mkdir(parents=True, exist_ok=True)
    rows = []
    for s in AUDIT_SERVICES:
        print("audit", s["key"], flush=True)
        rows.append(decide(s))
    fields = [
        "service",
        "exists",
        "post_id",
        "decision",
        "existing_status",
        "existing_slug",
        "existing_title",
        "focus_keyword",
        "proposed_slug",
        "match_reason",
        "notes",
    ]
    for dest in (REPORTS / "ahsa_batch11_audit.csv", STORE_DOCS / "ahsa_batch11_audit.csv"):
        with dest.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)
        print("Wrote", dest, flush=True)
    summary = {
        "auth_user": me.get("slug"),
        "audited": len(rows),
        "create_draft": sum(1 for r in rows if r["decision"] == "create_draft"),
        "skipped": sum(1 for r in rows if r["decision"] != "create_draft"),
        "rows": rows,
    }
    (REPORTS / "ahsa_batch11_audit_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(
        json.dumps(
            {k: summary[k] for k in ("audited", "create_draft", "skipped")},
            ensure_ascii=False,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
