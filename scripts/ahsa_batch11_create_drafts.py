# -*- coding: utf-8 -*-
"""Phase 2: create Ahsa batch-11 carpentry/glass drafts (≥1500 Arabic words)."""
from __future__ import annotations

import csv
import json
import os
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ahsa_batch11_content import (
    CARPENTRY_H2,
    GLASS_H2,
    arabic_word_count,
    build_html,
    secondary_note,
    seo_description,
    seo_title,
)
from ahsa_batch11_targets import CREATE_TARGETS, MEDIA
from ahsa_batch11_wp import confirm_user, create_draft, get_by_slug, update_rank_math

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports" / "ahsa-batch11"
STORE_DOCS = Path(
    os.environ.get(
        "AHSA_STORE_DOCS",
        "/cursor/stores/bc-64c23f33-0042-4da8-b945-442fb8d0b9d8/docs",
    )
)
STATE = REPORTS / "ahsa_batch11_creation_state.json"
AUDIT = REPORTS / "ahsa_batch11_audit.csv"
MIN_WORDS = 1500
PRIOR_H2 = [
    "نطاق هذه الخدمة في الأحساء",
    "السلامة أولاً",
    "الآفة أو نطاق الخدمة",
    "نوع السطح أو الفراغ",
    "تشخيص حالة الموقع",
    "مرحلة العمل الخاصة",
]


def load_audit():
    path = AUDIT if AUDIT.exists() else STORE_DOCS / "ahsa_batch11_audit.csv"
    with path.open(encoding="utf-8-sig") as f:
        return {r["service"]: r for r in csv.DictReader(f)}


def load_state():
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {"created": {}}


def save_state(state):
    REPORTS.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")


def uniqueness_gate(htmls, targets_by_key):
    issues, openers, fmap = [], {}, {}
    for key, html in htmls.items():
        paras = re.findall(r"<p>(.*?)</p>", html, flags=re.S)
        opener = re.sub(r"<[^>]+>", "", paras[0]).strip()[:180] if paras else ""
        block = re.search(r'<div class="faq">(.*?)</div>', html, flags=re.S)
        faqs = tuple(re.findall(r"<h3>(.*?)</h3>", block.group(1) if block else ""))
        for o, op in openers.items():
            if opener and opener == op:
                issues.append(f"cloned opener {key}/{o}")
        for o, fq in fmap.items():
            if faqs and faqs == fq:
                issues.append(f"cloned FAQ {key}/{o}")
        openers[key], fmap[key] = opener, faqs
        if len(faqs) < 3:
            issues.append(f"FAQ<3 {key}")
        if arabic_word_count(html) < MIN_WORDS:
            issues.append(f"thin {key}:{arabic_word_count(html)}")
        fam = targets_by_key[key]["family"]
        needed = CARPENTRY_H2 if fam == "carpentry" else GLASS_H2
        for n in needed:
            if n not in html:
                issues.append(f"missing {n} in {key}")
        other = GLASS_H2[0] if fam == "carpentry" else CARPENTRY_H2[0]
        if other in html:
            issues.append(f"wrong-family H2 in {key}")
        if "الأحساء" not in html:
            issues.append(f"no city {key}")
        for b in PRIOR_H2:
            if b in html:
                issues.append(f"prior H2 {key}: {b}")
        text_only = re.sub(r"https?://\S+", " ", re.sub(r"<[^>]+>", " ", html))
        eng = re.findall(r"\b[A-Za-z]{4,}\b", text_only)
        allow = {"wa", "tel", "rukn", "ahsa", "eltatawer", "contact", "services", "cities", "home", "cleaning"}
        eng = [e for e in eng if e.lower() not in allow]
        if eng:
            issues.append(f"english {key}:{sorted(set(eng))[:8]}")
    return issues


def main():
    me = confirm_user()
    print("Auth", me.get("slug"), flush=True)
    REPORTS.mkdir(parents=True, exist_ok=True)
    STORE_DOCS.mkdir(parents=True, exist_ok=True)
    decisions, state = load_audit(), load_state()
    targets_by_key = {t["key"]: t for t in CREATE_TARGETS}
    html_map = {}
    for t in CREATE_TARGETS:
        if decisions.get(t["service"], {}).get("decision", "create_draft") != "create_draft":
            continue
        html_map[t["key"]] = build_html(t)
    gate = uniqueness_gate(html_map, targets_by_key)
    if gate:
        raise SystemExit("Gate failed:\n- " + "\n- ".join(gate))
    print("Gate OK", len(html_map), flush=True)

    results = []
    for service, row in decisions.items():
        if row.get("decision") != "create_draft":
            results.append(
                {
                    "title": row.get("existing_title") or service,
                    "service": service,
                    "post_id": row.get("post_id", ""),
                    "link": "",
                    "slug": row.get("existing_slug") or row.get("proposed_slug", ""),
                    "focus_keyword": row.get("focus_keyword", ""),
                    "meta_description": "",
                    "word_count": "",
                    "status": "skipped",
                    "decision": row.get("decision", ""),
                    "skip_reason": row.get("match_reason") or row.get("decision", ""),
                }
            )

    for t in CREATE_TARGETS:
        row = decisions.get(t["service"], {})
        if row.get("decision", "create_draft") != "create_draft":
            continue
        html = html_map[t["key"]]
        wc = arabic_word_count(html)
        if wc < MIN_WORDS:
            raise SystemExit(f"Refusing thin draft {t['slug']}: {wc}")
        meta = seo_description(t["focus"], secondary_note(t))
        rm_title = seo_title(t["title"], t.get("emoji", "🛠️"))
        featured = MEDIA.get(t.get("media", "tools"))
        existing = get_by_slug(t["slug"])
        created_new = False
        if existing and existing.get("status") in ("draft", "publish", "pending", "private"):
            raise SystemExit(f"Slug occupied unexpectedly: {t['slug']} id={existing.get('id')}")
        elif t["slug"] in state.get("created", {}):
            from ahsa_batch11_wp import get_post

            post = get_post(state["created"][t["slug"]]["id"])
        else:
            post = create_draft(t["title"], html, t["slug"], t.get("categories") or [], featured)
            created_new = True
            try:
                update_rank_math(
                    post["id"],
                    {
                        "rank_math_title": rm_title,
                        "rank_math_description": meta,
                        "rank_math_focus_keyword": t["focus"],
                    },
                )
                rm_ok = True
            except Exception as e:
                rm_ok = False
                print("RankMath warn", e, flush=True)
            if post.get("status") != "draft":
                raise SystemExit(f"Unexpected status for {post.get('id')}: {post.get('status')}")
            state.setdefault("created", {})[t["slug"]] = {
                "id": post["id"],
                "link": post.get("link"),
                "word_count": wc,
                "rank_math": rm_ok,
                "family": t["family"],
            }
            save_state(state)
            print(f"Created {post['id']} {t['slug']} words={wc} family={t['family']}", flush=True)
            time.sleep(0.35)
        results.append(
            {
                "title": t["title"],
                "service": t["service"],
                "post_id": post.get("id", ""),
                "link": post.get("link", f"https://www.rukn-eltatawer.com/sa/?p={post.get('id')}"),
                "slug": t["slug"],
                "focus_keyword": t["focus"],
                "meta_description": meta,
                "word_count": wc,
                "status": "مسودة" if post.get("status") == "draft" else post.get("status", "مسودة"),
                "decision": "created" if created_new else "reused",
                "skip_reason": "",
            }
        )

    fields = [
        "title",
        "service",
        "post_id",
        "link",
        "slug",
        "focus_keyword",
        "meta_description",
        "word_count",
        "status",
        "decision",
        "skip_reason",
    ]
    for dest in (
        REPORTS / "ahsa_batch11_creation_report.csv",
        STORE_DOCS / "ahsa_batch11_creation_report.csv",
    ):
        with dest.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(results)
        print("Wrote", dest, flush=True)

    word_counts = {r["slug"]: r["word_count"] for r in results if r.get("word_count")}
    summary = {
        "auth_user": me.get("slug"),
        "drafted": sum(1 for r in results if not r.get("skip_reason") and r.get("post_id")),
        "skipped": sum(1 for r in results if r.get("skip_reason")),
        "word_counts": word_counts,
        "min_words": min(int(v) for v in word_counts.values()) if word_counts else 0,
        "max_words": max(int(v) for v in word_counts.values()) if word_counts else 0,
    }
    (REPORTS / "ahsa_batch11_creation_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2), flush=True)


if __name__ == "__main__":
    main()
