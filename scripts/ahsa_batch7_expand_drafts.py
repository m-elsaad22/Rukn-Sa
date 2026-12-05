# -*- coding: utf-8 -*-
"""Expand Ahsa batch-7 pest drafts in place to ≥1500 Arabic words."""
from __future__ import annotations
import csv, json, os, re, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ahsa_batch7_content import arabic_word_count, build_html, secondary_note, seo_description, seo_title
from ahsa_batch7_targets import CREATE_TARGETS
from ahsa_batch7_wp import confirm_user, get_post, update_draft, update_rank_math

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports" / "ahsa-batch7"
STORE_DOCS = Path(os.environ.get(
    "AHSA_STORE_DOCS",
    "/cursor/stores/bc-64c23f33-0042-4da8-b945-442fb8d0b9d8/docs",
))
STATE = REPORTS / "ahsa_batch7_creation_state.json"
H2 = [
    "الآفة أو نطاق الخدمة",
    "العلامات",
    "طريقة المكافحة",
    "اعتبارات الأمان",
    "الوقاية",
    "أسئلة شائعة",
]
IDS = {
    "spray": 24232, "roach": 24233, "termite": 24234, "ant": 24235,
    "bedbug": 24236, "rodent": 24237, "mosquito": 24238, "fly": 24239,
    "spider": 24240, "scorpion": 24241, "snake": 24242, "birds": 24243,
}
MIN_WORDS = 1500

def uniqueness_gate(htmls):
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
        for n in H2:
            if n not in html:
                issues.append(f"missing {n} in {key}")
        if "الأحساء" not in html:
            issues.append(f"no city {key}")
        for b in ["نوع السطح أو الفراغ", "حر الأحساء وتأثيره", "تشخيص الشبكة"]:
            if b in html:
                issues.append(f"prior H2 {key}")
        if "عنصر رقم" in html:
            issues.append(f"formulaic pad {key}")
    return issues

def main():
    me = confirm_user()
    print("Auth", me.get("slug"), flush=True)
    # Safety: never touch general pest page
    g = get_post(23827)
    g_mod = g.get("modified")
    print("23827 status", g.get("status"), "modified", g_mod, flush=True)

    REPORTS.mkdir(parents=True, exist_ok=True)
    STORE_DOCS.mkdir(parents=True, exist_ok=True)

    html_map = {t["key"]: build_html(t) for t in CREATE_TARGETS}
    gate = uniqueness_gate(html_map)
    if gate:
        raise SystemExit("Gate failed:\n- " + "\n- ".join(gate))
    print("Gate OK", len(html_map), flush=True)

    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {"created": {}}
    results = []
    # keep skipped general row
    results.append({
        "title": "شركة مكافحة الحشرات بالأحساء",
        "service": "مكافحة حشرات",
        "post_id": "23827",
        "link": "",
        "slug": "pest-control-ahsa",
        "focus_keyword": "مكافحة حشرات في الأحساء",
        "meta_description": "",
        "word_count": "",
        "status": "skipped",
        "decision": "keep_existing_primary",
        "skip_reason": "Primary Ahsa general pest page 23827 retained; untouched in expansion.",
    })

    for t in CREATE_TARGETS:
        pid = IDS[t["key"]]
        html = html_map[t["key"]]
        wc = arabic_word_count(html)
        meta = seo_description(t["focus"], secondary_note(t))
        rm_title = seo_title(t["title"], t.get("emoji", "🪲"))
        before = get_post(pid)
        if before.get("status") != "draft":
            raise SystemExit(f"Refusing to update non-draft {pid} status={before.get('status')}")
        if before.get("slug") != t["slug"]:
            raise SystemExit(f"Slug mismatch {pid}: {before.get('slug')} != {t['slug']}")
        post = update_draft(pid, html, title=t["title"])
        try:
            update_rank_math(pid, {
                "rank_math_title": rm_title,
                "rank_math_description": meta,
                "rank_math_focus_keyword": t["focus"],
            })
            rm_ok = True
        except Exception as e:
            rm_ok = False
            print("RankMath warn", pid, e, flush=True)
        # verify still draft
        after = get_post(pid)
        if after.get("status") != "draft":
            raise SystemExit(f"Status changed unexpectedly for {pid}")
        state.setdefault("created", {})[t["slug"]] = {
            "id": pid,
            "link": after.get("link") or f"https://www.rukn-eltatawer.com/sa/?p={pid}",
            "word_count": wc,
            "rank_math": rm_ok,
            "expanded": True,
        }
        STATE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Expanded {pid} {t['slug']} words={wc}", flush=True)
        results.append({
            "title": t["title"],
            "service": t["service"],
            "post_id": pid,
            "link": after.get("link") or f"https://www.rukn-eltatawer.com/sa/?p={pid}",
            "slug": t["slug"],
            "focus_keyword": t["focus"],
            "meta_description": meta,
            "word_count": wc,
            "status": "مسودة",
            "decision": "expanded",
            "skip_reason": "",
        })
        time.sleep(0.35)

    # confirm 23827 untouched
    g2 = get_post(23827)
    if g2.get("modified") != g_mod:
        raise SystemExit("ERROR: 23827 was modified during expansion")
    print("Confirmed 23827 untouched", flush=True)

    fields = ["title","service","post_id","link","slug","focus_keyword","meta_description","word_count","status","decision","skip_reason"]
    for dest in (REPORTS / "ahsa_batch7_creation_report.csv", STORE_DOCS / "ahsa_batch7_creation_report.csv"):
        with dest.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(results)
        print("Wrote", dest, flush=True)

    summary = {
        "auth_user": me.get("slug"),
        "expanded": sum(1 for r in results if r.get("decision") == "expanded"),
        "skipped": sum(1 for r in results if r.get("skip_reason")),
        "word_counts": {r["slug"]: r["word_count"] for r in results if r.get("word_count")},
        "min_words": min(int(r["word_count"]) for r in results if r.get("word_count")),
        "max_words": max(int(r["word_count"]) for r in results if r.get("word_count")),
    }
    (REPORTS / "ahsa_batch7_creation_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2), flush=True)

if __name__ == "__main__":
    main()
