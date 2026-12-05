# -*- coding: utf-8 -*-
"""Phase 1: audit Ahsa batch-7 specialized pest services."""
from __future__ import annotations
import csv, json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ahsa_batch7_targets import AUDIT_SERVICES, CITY_AR
from ahsa_batch7_wp import confirm_user, get_by_slug, get_post, search_posts

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports" / "ahsa-batch7"
STORE_DOCS = Path(os.environ.get("AHSA_STORE_DOCS", "/cursor/stores/bc-64c23f33-0042-4da8-b945-442fb8d0b9d8/docs"))
AHSA = ("أحساء", "احساء", "ahsa", "Ahsa", "الأحساء")
PEST = ("مكافحة", "حشر", "صراص", "نمل", "بق", "فأر", "فئران", "قوارض", "ناموس", "بعوض", "ذباب", "عنكبوت", "عناكب", "عقرب", "ثعبان", "حمام", "طيور", "مبيد", "pest", "insect", "roach", "termite", "rodent", "mosquito", "snake", "pigeon", "spray")

def title_of(p):
    t = p.get("title") or {}
    return (t.get("raw") or t.get("rendered") or "").strip()

def is_ahsa(p):
    return any(m in title_of(p)+" "+(p.get("slug") or "") for m in AHSA)

def is_pestish(p):
    blob = (title_of(p)+" "+(p.get("slug") or "")).lower()
    return any(m.lower() in blob for m in PEST)

def intent_hits(service):
    seen = {}
    # One tight Ahsa query per service — broad multi-query search hangs on this WP host.
    for q in (f"{service} {CITY_AR}",):
        print(f"  search: {q}", flush=True)
        for p in search_posts(q):
            if is_ahsa(p) and is_pestish(p):
                tit = title_of(p)
                if any(x in tit for x in ("كشف تسربات", "عزل ", "تنظيف ", "تسليك", "صيانة مكيف", "سباكة")):
                    continue
                seen[p["id"]] = p
    return list(seen.values())

def decide(row):
    service, slug, key = row["service"], row["slug"], row["key"]
    if key == "pest_general":
        primary = get_post(23827)
        return {"service": service, "exists": "yes", "post_id": "23827", "decision": "keep_existing_primary",
                "existing_status": primary.get("status","publish"), "existing_slug": primary.get("slug","pest-control-ahsa"),
                "existing_title": title_of(primary), "focus_keyword": row["focus"], "proposed_slug": slug,
                "match_reason": f"Primary Ahsa general pest page 23827 retained ({title_of(primary)}); no new general مكافحة حشرات draft.",
                "notes": "Do not edit/delete/redirect 23827 in this batch."}
    by_slug = get_by_slug(slug)
    hits = intent_hits(service)
    strong = []
    stem = slug.replace("-ahsa","")
    for p in hits:
        if p["id"] == 23827 and key != "pest_general":
            continue
        tit, sp = title_of(p), p.get("slug") or ""
        if service in tit or stem in sp or row["title"].replace(" في الأحساء","") in tit:
            strong.append(p)
    if by_slug and by_slug.get("status") in ("draft","publish","pending","private"):
        tit = title_of(by_slug)
        # Same-title draft from this batch (partial prior run): reuse + Rank Math only.
        if by_slug.get("status") == "draft" and (tit == row["title"] or row["title"] in tit or service in tit):
            return {"service": service, "exists": "yes", "post_id": str(by_slug["id"]), "decision": "create_draft",
                    "existing_status": by_slug.get("status"), "existing_slug": by_slug.get("slug"),
                    "existing_title": tit, "focus_keyword": row["focus"], "proposed_slug": slug,
                    "match_reason": "Same-title draft already present; reuse without body edit",
                    "notes": "Complete Rank Math only; do not rewrite body."}
        return {"service": service, "exists": "yes", "post_id": str(by_slug["id"]), "decision": "skip_existing_slug",
                "existing_status": by_slug.get("status"), "existing_slug": by_slug.get("slug"),
                "existing_title": tit, "focus_keyword": row["focus"], "proposed_slug": slug,
                "match_reason": "Proposed slug already occupied", "notes": ""}
    if strong:
        p = strong[0]
        # Do not treat our own batch draft IDs as duplicate-intent skips when slug was missing
        if p.get("status") == "draft" and (p.get("slug") or "") == slug:
            pass
        else:
            return {"service": service, "exists": "yes", "post_id": str(p["id"]), "decision": "skip_duplicate_intent",
                    "existing_status": p.get("status"), "existing_slug": p.get("slug"),
                    "existing_title": title_of(p), "focus_keyword": row["focus"], "proposed_slug": slug,
                    "match_reason": "Existing Ahsa post covers same search intent", "notes": ""}
    return {"service": service, "exists": "no", "post_id": "", "decision": "create_draft",
            "existing_status": "", "existing_slug": "", "existing_title": "",
            "focus_keyword": row["focus"], "proposed_slug": slug, "match_reason": "",
            "notes": "Missing specialized Ahsa pest page; draft only."}

def main():
    me = confirm_user(); print("Auth", me.get("slug"), flush=True)
    REPORTS.mkdir(parents=True, exist_ok=True); STORE_DOCS.mkdir(parents=True, exist_ok=True)
    rows = []
    for s in AUDIT_SERVICES:
        print("audit", s["key"], flush=True)
        rows.append(decide(s))
    fields = ["service","exists","post_id","decision","existing_status","existing_slug","existing_title","focus_keyword","proposed_slug","match_reason","notes"]
    for dest in (REPORTS/"ahsa_batch7_audit.csv", STORE_DOCS/"ahsa_batch7_audit.csv"):
        with dest.open("w", encoding="utf-8-sig", newline="") as f:
            w=csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
        print("Wrote", dest)
    summary={"auth_user": me.get("slug"), "audited": len(rows),
             "create_draft": sum(1 for r in rows if r["decision"]=="create_draft"),
             "skipped": sum(1 for r in rows if r["decision"]!="create_draft"), "rows": rows}
    (REPORTS/"ahsa_batch7_audit_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k:summary[k] for k in ("audited","create_draft","skipped")}, ensure_ascii=False))

if __name__ == "__main__":
    main()
