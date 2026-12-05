# -*- coding: utf-8 -*-
"""Phase 1: audit Ahsa batch-6 specialized cleaning vs WP."""

from __future__ import annotations
import csv, json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ahsa_batch6_targets import AUDIT_SERVICES, CITY_AR
from ahsa_batch6_wp import confirm_user, get_by_slug, get_post, search_posts

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports" / "ahsa-batch6"
STORE_DOCS = Path(os.environ.get("AHSA_STORE_DOCS", "/cursor/stores/bc-64c23f33-0042-4da8-b945-442fb8d0b9d8/docs"))
AHSA = ("أحساء", "احساء", "ahsa", "Ahsa", "الأحساء")
CLEAN = ("تنظيف", "جلي", "تعقيم", "سجاد", "كنب", "مدخ", "شفاط", "clean", "marble", "polish", "steam", "carpet", "sofa", "villa", "facade", "mattress", "curtain")

def title_of(p):
    t = p.get("title") or {}
    return (t.get("raw") or t.get("rendered") or "").strip()

def is_ahsa(p):
    return any(m in title_of(p)+" "+(p.get("slug") or "") for m in AHSA)

def is_cleanish(p):
    blob = (title_of(p)+" "+(p.get("slug") or "")).lower()
    return any(m.lower() in blob for m in CLEAN)

def intent_hits(service):
    seen = {}
    for q in (f"{service} {CITY_AR}", f"{service} بالأحساء", f"{service} الأحساء"):
        for p in search_posts(q, status="any"):
            if is_ahsa(p) and is_cleanish(p):
                tit = title_of(p)
                if any(x in tit for x in ("تسليك", "بيارات", "مجاري الهواء", "عزل ", "كشف تسربات", "صيانة ")):
                    continue
                seen[p["id"]] = p
    return list(seen.values())

def decide(row):
    service, slug, key = row["service"], row["slug"], row["key"]
    if key == "home_general":
        primary = get_post(23825)
        return {
            "service": service, "exists": "yes", "post_id": "23825",
            "decision": "keep_existing_primary",
            "existing_status": primary.get("status", "publish"),
            "existing_slug": primary.get("slug", "home-cleaning-ahsa"),
            "existing_title": title_of(primary),
            "focus_keyword": row["focus"], "proposed_slug": slug,
            "match_reason": f"Primary Ahsa home-cleaning page 23825 retained ({title_of(primary)}); no new تنظيف منازل draft.",
            "notes": "Do not edit/delete/redirect 23825 in this batch.",
        }
    by_slug = get_by_slug(slug)
    hits = intent_hits(service)
    strong = []
    stem = slug.replace("-ahsa", "")
    for p in hits:
        if p["id"] == 23825 and key != "home_general":
            continue
        tit, sp = title_of(p), p.get("slug") or ""
        if service in tit or stem in sp or row["title"].replace(" في الأحساء","") in tit:
            strong.append(p)
    if by_slug and by_slug.get("status") in ("draft","publish","pending","private"):
        return {"service": service, "exists": "yes", "post_id": str(by_slug["id"]), "decision": "skip_existing_slug",
                "existing_status": by_slug.get("status"), "existing_slug": by_slug.get("slug"),
                "existing_title": title_of(by_slug), "focus_keyword": row["focus"], "proposed_slug": slug,
                "match_reason": "Proposed slug already occupied", "notes": ""}
    if strong:
        p = strong[0]
        return {"service": service, "exists": "yes", "post_id": str(p["id"]), "decision": "skip_duplicate_intent",
                "existing_status": p.get("status"), "existing_slug": p.get("slug"),
                "existing_title": title_of(p), "focus_keyword": row["focus"], "proposed_slug": slug,
                "match_reason": "Existing Ahsa post covers same search intent", "notes": ""}
    return {"service": service, "exists": "no", "post_id": "", "decision": "create_draft",
            "existing_status": "", "existing_slug": "", "existing_title": "",
            "focus_keyword": row["focus"], "proposed_slug": slug, "match_reason": "",
            "notes": "Missing specialized Ahsa cleaning page; draft only."}

def main():
    me = confirm_user()
    print(f"Auth OK: {me.get('slug')}")
    REPORTS.mkdir(parents=True, exist_ok=True)
    STORE_DOCS.mkdir(parents=True, exist_ok=True)
    rows = [decide(s) for s in AUDIT_SERVICES]
    fields = ["service","exists","post_id","decision","existing_status","existing_slug","existing_title","focus_keyword","proposed_slug","match_reason","notes"]
    for dest in (REPORTS/"ahsa_batch6_audit.csv", STORE_DOCS/"ahsa_batch6_audit.csv"):
        with dest.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
        print("Wrote", dest)
    summary = {"auth_user": me.get("slug"), "audited": len(rows),
               "create_draft": sum(1 for r in rows if r["decision"]=="create_draft"),
               "skipped": sum(1 for r in rows if r["decision"]!="create_draft"), "rows": rows}
    (REPORTS/"ahsa_batch6_audit_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: summary[k] for k in ("audited","create_draft","skipped")}, ensure_ascii=False))

if __name__ == "__main__":
    main()
