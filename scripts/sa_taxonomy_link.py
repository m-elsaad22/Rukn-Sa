# -*- coding: utf-8 -*-
"""
RSCA-9: Link every SA post/draft to city + service categories.

Usage:
  export WP_APP_PASSWORD='...'
  python3 scripts/sa_taxonomy_link.py --phase inventory
  python3 scripts/sa_taxonomy_link.py --phase apply
  python3 scripts/sa_taxonomy_link.py --phase rescan
"""

from __future__ import annotations

import argparse
import csv
import html
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import sa_taxonomy_maps as maps  # noqa: E402
import sa_taxonomy_wp as wp  # noqa: E402

REPORTS = ROOT / "reports" / "sa-taxonomy"
STORE_DOCS = Path(
    os.environ.get(
        "RSCA_DOCS",
        "/cursor/stores/bc-64c23f33-0042-4da8-b945-442fb8d0b9d8/docs",
    )
)
STATE = REPORTS / "state.json"


def strip_title(t: Any) -> str:
    if isinstance(t, dict):
        t = t.get("rendered") or t.get("raw") or ""
    return html.unescape(str(t)).strip()


def load_terms() -> Tuple[Dict[str, dict], Dict[int, dict], Dict[str, dict], Dict[int, dict]]:
    cities = wp.fetch_all("cities", {"hide_empty": "false"})
    cats = wp.fetch_all("categories", {"hide_empty": "false"})
    city_by_name: Dict[str, dict] = {}
    city_by_id: Dict[int, dict] = {}
    for c in cities:
        city_by_id[c["id"]] = c
        # Prefer higher-count term when duplicate names (الرياض)
        prev = city_by_name.get(c["name"])
        if prev is None or c.get("count", 0) > prev.get("count", 0):
            city_by_name[c["name"]] = c
    cat_by_slug = {c["slug"]: c for c in cats}
    cat_by_id = {c["id"]: c for c in cats}
    return city_by_name, city_by_id, cat_by_slug, cat_by_id


def fetch_posts() -> List[dict]:
    fields = "id,title,slug,status,categories,cities,link,date,modified"
    pub = wp.fetch_all("posts", {"status": "publish", "_fields": fields})
    dr = wp.fetch_all("posts", {"status": "draft", "_fields": fields})
    return pub + dr


def ensure_city(
    name: str,
    city_by_name: Dict[str, dict],
    created: List[dict],
    dry_run: bool,
) -> Optional[int]:
    if name in city_by_name:
        return city_by_name[name]["id"]
    slug = maps.slugify_ar_city(name)
    desc = maps.CITY_DESCRIPTIONS.get(
        name, f"مدينة {name} في المملكة العربية السعودية — خدمات ركن التطور المحلية."
    )
    if dry_run:
        created.append(
            {
                "term": name,
                "taxonomy": "cities",
                "parent": 0,
                "description": desc,
                "slug": slug,
                "dry_run": True,
            }
        )
        # synthetic id for planning
        fake_id = -1000 - len(created)
        city_by_name[name] = {"id": fake_id, "name": name, "slug": slug, "count": 0}
        return fake_id
    term = wp.create_term("cities", name=name, slug=slug, description=desc, parent=0)
    city_by_name[name] = term
    created.append(
        {
            "term": name,
            "taxonomy": "cities",
            "parent": 0,
            "description": desc,
            "slug": term.get("slug", slug),
            "id": term["id"],
        }
    )
    time.sleep(0.15)
    return term["id"]


def ensure_create_cats(
    cat_by_slug: Dict[str, dict],
    cat_by_id: Dict[int, dict],
    created: List[dict],
    dry_run: bool,
) -> Dict[str, int]:
    """Create CREATE_CATS leaves; return stem -> new/existing leaf id."""
    out: Dict[str, int] = {}
    for stem, (name, parent, desc) in maps.CREATE_CATS.items():
        # Prefer existing by name or intended slug
        existing = None
        for c in cat_by_id.values():
            if c["name"] == name:
                existing = c
                break
        if existing is None and stem in cat_by_slug:
            existing = cat_by_slug[stem]
        if existing:
            out[stem] = existing["id"]
            continue
        slug = stem
        if dry_run:
            created.append(
                {
                    "term": name,
                    "taxonomy": "category",
                    "parent": parent,
                    "description": desc,
                    "slug": slug,
                    "dry_run": True,
                }
            )
            fake = -2000 - len(created)
            out[stem] = fake
            cat_by_id[fake] = {"id": fake, "name": name, "slug": slug, "parent": parent}
            continue
        term = wp.create_term(
            "categories", name=name, slug=slug, description=desc, parent=parent
        )
        cat_by_slug[term["slug"]] = term
        cat_by_id[term["id"]] = term
        out[stem] = term["id"]
        created.append(
            {
                "term": name,
                "taxonomy": "category",
                "parent": parent,
                "description": desc,
                "slug": term.get("slug", slug),
                "id": term["id"],
            }
        )
        time.sleep(0.15)
    return out


def desired_for_post(
    post: dict,
    city_by_name: Dict[str, dict],
    created_terms: List[dict],
    create_cat_ids: Dict[str, int],
    dry_run: bool,
) -> Tuple[List[int], List[int], str, Optional[str], str]:
    """
    Returns (desired_cities, desired_categories, stem, city_name|None, note)
    """
    title = strip_title(post.get("title"))
    slug = post.get("slug") or ""
    city_name, stem, note = maps.parse_city_and_stem(slug, title)

    # Fix stems that are full water-leak-detection-* when city parse failed earlier patterns
    if stem.startswith("water-leak-detection-"):
        # try again with known suffix table after stripping prefix wrongly kept
        rest = stem[len("water-leak-detection-") :]
        if rest in maps.EXISTING_CITY_BY_SLUG_HINT:
            city_name = maps.EXISTING_CITY_BY_SLUG_HINT[rest]
            stem = "water-leak-detection"
            note = f"reparse:{rest}"

    city_ids: List[int] = []
    if city_name:
        cid = ensure_city(city_name, city_by_name, created_terms, dry_run=dry_run)
        if cid:
            city_ids = [cid]

    cat_ids: List[int] = [maps.PARENT["services"]]  # always keep الخدمات
    extra = list(maps.STEM_CATS.get(stem, []))

    # Attach CREATE_CATS leaf when stem matches
    if stem in create_cat_ids:
        leaf = create_cat_ids[stem]
        extra.append(leaf)
        # also parent from CREATE_CATS
        _name, parent, _d = maps.CREATE_CATS[stem]
        extra.append(parent)

    # Heuristic fallbacks by stem keywords
    if not extra:
        s = stem
        if "clean" in s or "tanzif" in s or "tnzyf" in s:
            extra = [maps.PARENT["cleaning"]]
        elif "pest" in s or "control" in s or "mkafhh" in s:
            extra = [maps.PARENT["pest"]]
        elif (
            "leak" in s
            or "insul" in s
            or "waterproof" in s
            or "humidity" in s
            or "moisture" in s
            or "azl" in s
            or "kshf" in s
        ):
            extra = [maps.PARENT["leak_insul"]]
            if "leak" in s or "kshf" in s or "moisture" in s:
                extra.append(maps.LEAF["water-leak-detection"])
            if "moisture" in s or "humidity" in s or "damp" in s or "mold" in s:
                extra.append(maps.LEAF["damp-mold-treatment"])
            if "roof" in s or "azl" in s:
                extra.append(maps.LEAF["roof-insulation"])
        elif "electric" in s or "electrician" in s or "lighting" in s or "breaker" in s or "wiring" in s:
            extra = [maps.PARENT["maintenance"], maps.LEAF["electrical-maintenance"]]
        elif "plumb" in s or "plumber" in s or "drain" in s or "heater" in s or "pump" in s or "sbakh" in s:
            extra = [maps.PARENT["plumber"], maps.PARENT["maintenance"], maps.LEAF["plumbing-maintenance"]]
        elif "paint" in s or "painter" in s or "decor" in s or "gypsum" in s or "wallpaper" in s:
            extra = [maps.PARENT["install_finish"]]
        elif "moving" in s or "shipping" in s or "freight" in s or "storage" in s:
            extra = [maps.PARENT["moving"]]
        elif "garden" in s or "grass" in s or "irrigation" in s or "pergola" in s or "landscap" in s:
            extra = [maps.PARENT["landscape"]]
        elif "solar" in s:
            extra = [maps.PARENT["solar"]]
        elif "ac-" in s or "maintenance" in s or "syanh" in s or "maint" in s:
            extra = [maps.PARENT["maintenance"]]
        elif "pool" in s:
            extra = [maps.PARENT["pools"]]
        else:
            note = note + "|unclear-service" if "unclear" not in note else note

    cat_ids.extend(extra)
    # dedupe preserving order
    cat_ids = list(dict.fromkeys(cat_ids))
    city_ids = list(dict.fromkeys(city_ids))
    return city_ids, cat_ids, stem, city_name, note


def _term_name(term_id: int, lookup: Dict[int, dict]) -> str:
    t = lookup.get(term_id) or {}
    return str(t.get("name") or "")


def _covered_by_same_name(want_id: int, current_ids: List[int], lookup: Dict[int, dict]) -> bool:
    """Polylang keeps per-language term IDs; same Arabic name counts as linked."""
    if want_id in current_ids:
        return True
    want_name = _term_name(want_id, lookup)
    if not want_name:
        return False
    return any(_term_name(i, lookup) == want_name for i in current_ids)


def plan_changes(
    posts: List[dict],
    city_by_name: Dict[str, dict],
    city_by_id: Dict[int, dict],
    cat_by_id: Dict[int, dict],
    create_cat_ids: Dict[str, int],
    created_terms: List[dict],
    dry_run: bool,
) -> List[dict]:
    rows = []
    for p in posts:
        cur_cities = list(p.get("cities") or [])
        cur_cats = list(p.get("categories") or [])
        want_cities, want_cats, stem, city_name, note = desired_for_post(
            p, city_by_name, created_terms, create_cat_ids, dry_run=dry_run
        )

        # Additive cities/cats, but skip language-variant duplicates (Polylang AR/EN
        # terms share the Arabic display name; WP silently drops cross-lang IDs).
        final_cities = list(cur_cities)
        for c in want_cities:
            if c > 0 and not _covered_by_same_name(c, final_cities, city_by_id):
                final_cities.append(c)
        if not want_cities and not cur_cities:
            note = note if "unclear" in note else (note + "|no-city")

        final_cats = list(cur_cats)
        for c in want_cats:
            if c > 0 and not _covered_by_same_name(c, final_cats, cat_by_id):
                final_cats.append(c)

        cities_added = [c for c in final_cities if c not in cur_cities]
        cats_added = [c for c in final_cats if c not in cur_cats]
        # Also drop "adds" that are only AR IDs already represented by EN same-name terms
        cities_added = [
            c for c in cities_added if not _covered_by_same_name(c, cur_cities, city_by_id)
        ]
        cats_added = [
            c for c in cats_added if not _covered_by_same_name(c, cur_cats, cat_by_id)
        ]
        # Keep finals aligned with what we can actually write
        final_cities = list(cur_cities) + cities_added
        final_cats = list(cur_cats) + cats_added
        # English posts already linked via Polylang -en terms
        if (p.get("slug") or "").startswith("en-") and cur_cities and cur_cats:
            note = note if "en-lang-ok" in note else (note + "|en-lang-ok")
        needs = bool(cities_added or cats_added)

        def names(ids, lookup):
            out = []
            for i in ids:
                t = lookup.get(i) or city_by_name.get(
                    next((n for n, v in city_by_name.items() if v.get("id") == i), ""),
                    {},
                )
                if isinstance(t, dict) and t.get("name"):
                    out.append(t["name"])
                else:
                    # try cat
                    t2 = cat_by_id.get(i)
                    out.append(t2["name"] if t2 else str(i))
            return out

        rows.append(
            {
                "post_id": p["id"],
                "status": p.get("status"),
                "slug": p.get("slug"),
                "title": strip_title(p.get("title")),
                "stem": stem,
                "city_inferred": city_name or "",
                "note": note,
                "needs_update": needs,
                "cities_before": cur_cities,
                "cats_before": cur_cats,
                "cities_after": final_cities,
                "cats_after": final_cats,
                "cities_added": cities_added,
                "cats_added": cats_added,
                "cities_added_names": names(cities_added, city_by_id),
                "cats_added_names": [cat_by_id.get(i, {}).get("name", str(i)) for i in cats_added],
                "unclear": ("unclear" in note) or (not city_name and not cur_cities),
            }
        )
    return rows


def write_csv(path: Path, rows: List[dict], fieldnames: List[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            flat = dict(r)
            for k, v in list(flat.items()):
                if isinstance(v, (list, dict)):
                    flat[k] = json.dumps(v, ensure_ascii=False)
            w.writerow(flat)


def write_audit_before(posts: List[dict], city_by_id, cat_by_id, path: Path) -> None:
    rows = []
    for p in posts:
        cities = p.get("cities") or []
        cats = p.get("categories") or []
        rows.append(
            {
                "post_id": p["id"],
                "status": p.get("status"),
                "slug": p.get("slug"),
                "title": strip_title(p.get("title")),
                "link": p.get("link"),
                "cities": json.dumps(
                    [city_by_id.get(i, {}).get("name", i) for i in cities],
                    ensure_ascii=False,
                ),
                "city_ids": json.dumps(cities),
                "categories": json.dumps(
                    [cat_by_id.get(i, {}).get("name", i) for i in cats],
                    ensure_ascii=False,
                ),
                "category_ids": json.dumps(cats),
                "has_city": bool(cities),
                "has_non_generic_cat": bool(set(cats) - {2457, 3633}),
            }
        )
    write_csv(
        path,
        rows,
        [
            "post_id",
            "status",
            "slug",
            "title",
            "link",
            "cities",
            "city_ids",
            "categories",
            "category_ids",
            "has_city",
            "has_non_generic_cat",
        ],
    )


def apply_updates(rows: List[dict], sleep: float = 0.12) -> Tuple[int, List[dict]]:
    updated = 0
    errors = []
    todo = [r for r in rows if r["needs_update"]]
    for i, r in enumerate(todo, 1):
        try:
            wp.update_post_taxonomies(
                r["post_id"],
                categories=r["cats_after"],
                cities=r["cities_after"],
            )
            updated += 1
            if i % 25 == 0 or i == len(todo):
                print(f"  updated {i}/{len(todo)}", flush=True)
            time.sleep(sleep)
        except Exception as e:  # noqa: BLE001
            errors.append({"post_id": r["post_id"], "error": str(e)})
            print(f"  ERR {r['post_id']}: {e}", flush=True)
            time.sleep(1)
    return updated, errors


def write_final_report(
    path: Path,
    scanned: int,
    updated: int,
    terms_created: int,
    unclear: int,
    created_terms: List[dict],
    errors: List[dict],
    publish_n: int,
    draft_n: int,
    cities_added_posts: int,
    cats_added_posts: int,
) -> None:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# SA Taxonomy Linking — Final Report (RSCA-9)",
        "",
        f"**Site:** https://www.rukn-eltatawer.com/sa/",
        f"**Date:** {now}",
        f"**Scope:** published posts + drafts; taxonomies only (no body/title/slug/SEO edits).",
        "",
        "## Counts",
        "",
        "| Metric | Count |",
        "|--------|------:|",
        f"| Scanned | {scanned} |",
        f"| Published | {publish_n} |",
        f"| Drafts | {draft_n} |",
        f"| Posts updated | {updated} |",
        f"| Posts with cities added | {cities_added_posts} |",
        f"| Posts with categories added | {cats_added_posts} |",
        f"| Terms created | {terms_created} |",
        f"| Unclear (city and/or service) | {unclear} |",
        f"| Update errors | {len(errors)} |",
        "",
        "## Rules applied",
        "",
        "- Additive taxonomy assignment; existing correct terms kept.",
        "- Prefer existing city/category terms by Arabic name / slug; create only when missing.",
        "- No city-service combo categories (pattern not present on site).",
        "- Primary city when clear; neighborhood variants mapped to parent city (e.g. غرب الرياض → الرياض).",
        "- الهفوف / المبرز mapped to الأحساء.",
        "- Duplicate الرياض terms: prefer high-count term id when assigning new links.",
        "- Article bodies, titles, slugs, and SEO meta untouched.",
        "",
        "## Created terms",
        "",
    ]
    if not created_terms:
        lines.append("_None._")
    else:
        lines.append("| Term | Taxonomy | Parent | Slug |")
        lines.append("|------|----------|-------:|------|")
        for t in created_terms:
            lines.append(
                f"| {t['term']} | {t['taxonomy']} | {t.get('parent', 0)} | {t.get('slug', '')} |"
            )
    lines.extend(["", "## Unclear / human review", ""])
    lines.append(
        "See `sa_taxonomy_changes.csv` rows where `unclear` is true "
        "(national guides without a city, or stems without a confident service family)."
    )
    if errors:
        lines.extend(["", "## Errors", ""])
        for e in errors[:50]:
            lines.append(f"- Post {e['post_id']}: {e['error'][:200]}")
    lines.extend(
        [
            "",
            "## Deliverables",
            "",
            "- `sa_taxonomy_audit_before.csv`",
            "- `sa_taxonomy_changes.csv`",
            "- `sa_taxonomy_created_terms.csv`",
            "- `sa_taxonomy_final_report.md`",
            "",
        ]
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def sync_docs(*files: Path) -> None:
    STORE_DOCS.mkdir(parents=True, exist_ok=True)
    for f in files:
        if f.exists():
            dest = STORE_DOCS / f.name
            dest.write_bytes(f.read_bytes())
            print(f"synced {dest}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase", choices=["inventory", "apply", "rescan", "all"], default="all")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    REPORTS.mkdir(parents=True, exist_ok=True)

    print("Loading terms…", flush=True)
    city_by_name, city_by_id, cat_by_slug, cat_by_id = load_terms()
    print(f"  cities={len(city_by_id)} categories={len(cat_by_id)}", flush=True)

    print("Fetching posts…", flush=True)
    posts = fetch_posts()
    publish_n = sum(1 for p in posts if p.get("status") == "publish")
    draft_n = sum(1 for p in posts if p.get("status") == "draft")
    print(f"  posts={len(posts)} publish={publish_n} draft={draft_n}", flush=True)

    audit_path = REPORTS / "sa_taxonomy_audit_before.csv"
    if args.phase in ("inventory", "all"):
        write_audit_before(posts, city_by_id, cat_by_id, audit_path)
        print(f"wrote {audit_path}", flush=True)

    created_terms: List[dict] = []
    dry = args.dry_run or args.phase == "inventory"

    print("Ensuring CREATE_CATS…", flush=True)
    create_cat_ids = ensure_create_cats(
        cat_by_slug, cat_by_id, created_terms, dry_run=dry and args.phase == "inventory"
    )
    # refresh cat names for reporting
    for stem, cid in create_cat_ids.items():
        if cid > 0 and cid not in cat_by_id:
            pass
        # merge into STEM maps dynamically
        if stem in maps.STEM_CATS:
            maps.STEM_CATS[stem] = list(
                dict.fromkeys(maps.STEM_CATS[stem] + [cid, maps.CREATE_CATS[stem][1]])
            )
        else:
            maps.STEM_CATS[stem] = [cid, maps.CREATE_CATS[stem][1]]

    print("Planning…", flush=True)
    # When applying, create cities/cats for real
    if args.phase in ("apply", "all", "rescan") and not args.dry_run:
        # re-run create cats for real if inventory was dry
        created_terms = [t for t in created_terms if not t.get("dry_run")]
        create_cat_ids = ensure_create_cats(cat_by_slug, cat_by_id, created_terms, dry_run=False)

    rows = plan_changes(
        posts,
        city_by_name,
        city_by_id,
        cat_by_id,
        create_cat_ids,
        created_terms,
        dry_run=args.dry_run or args.phase == "inventory",
    )

    # Materialize any cities that plan requested (ensure_city already called inside plan)
    # Rebuild city_by_id with new terms
    for name, c in city_by_name.items():
        city_by_id[c["id"]] = c

    changes_path = REPORTS / "sa_taxonomy_changes.csv"
    write_csv(
        changes_path,
        rows,
        [
            "post_id",
            "status",
            "title",
            "slug",
            "stem",
            "city_inferred",
            "cities_added_names",
            "cats_added_names",
            "cities_added",
            "cats_added",
            "note",
            "unclear",
            "needs_update",
        ],
    )
    print(f"wrote {changes_path}", flush=True)

    need = sum(1 for r in rows if r["needs_update"])
    unclear = sum(1 for r in rows if r["unclear"])
    print(f"need_update={need} unclear={unclear} created_planned={len(created_terms)}", flush=True)

    errors: List[dict] = []
    updated = 0
    if args.phase in ("apply", "all", "rescan") and not args.dry_run:
        # Ensure cities for real: re-plan with dry_run False after creating cats
        # Cities may have been created with fake ids during dry plan — recreate properly
        created_terms = [t for t in created_terms if not t.get("dry_run")]
        # reload cities from WP after cat creates
        city_by_name, city_by_id, cat_by_slug, cat_by_id = load_terms()
        create_cat_ids = ensure_create_cats(cat_by_slug, cat_by_id, created_terms, dry_run=False)
        for stem, cid in create_cat_ids.items():
            maps.STEM_CATS[stem] = list(
                dict.fromkeys(
                    (maps.STEM_CATS.get(stem) or []) + [cid, maps.CREATE_CATS[stem][1]]
                )
            )
        created_before_plan = len(created_terms)
        rows = plan_changes(
            posts,
            city_by_name,
            city_by_id,
            cat_by_id,
            create_cat_ids,
            created_terms,
            dry_run=False,
        )
        # refresh lookups after city creates during plan
        for name, c in city_by_name.items():
            city_by_id[c["id"]] = c
        write_csv(
            changes_path,
            rows,
            [
                "post_id",
                "status",
                "title",
                "slug",
                "stem",
                "city_inferred",
                "cities_added_names",
                "cats_added_names",
                "cities_added",
                "cats_added",
                "note",
                "unclear",
                "needs_update",
            ],
        )
        print(f"Applying {sum(1 for r in rows if r['needs_update'])} updates…", flush=True)
        updated, errors = apply_updates(rows)
        print(f"updated={updated} errors={len(errors)} new_terms={len(created_terms)}", flush=True)

    if args.phase in ("rescan", "all") and not args.dry_run:
        print("Re-scanning for new posts…", flush=True)
        known_ids = {r["post_id"] for r in rows}
        posts2 = fetch_posts()
        new_posts = [p for p in posts2 if p["id"] not in known_ids]
        # Also re-check any post that still needs taxonomy (e.g. created mid-run)
        print(f"  new posts since plan: {len(new_posts)}", flush=True)
        if new_posts:
            city_by_name, city_by_id, cat_by_slug, cat_by_id = load_terms()
            create_cat_ids = ensure_create_cats(
                cat_by_slug, cat_by_id, created_terms, dry_run=False
            )
            for stem, cid in create_cat_ids.items():
                maps.STEM_CATS[stem] = list(
                    dict.fromkeys(
                        (maps.STEM_CATS.get(stem) or [])
                        + [cid, maps.CREATE_CATS[stem][1]]
                    )
                )
            extra_rows = plan_changes(
                new_posts,
                city_by_name,
                city_by_id,
                cat_by_id,
                create_cat_ids,
                created_terms,
                dry_run=False,
            )
            u2, e2 = apply_updates(extra_rows)
            updated += u2
            errors.extend(e2)
            rows.extend(extra_rows)
            posts = posts2
            write_csv(
                changes_path,
                rows,
                [
                    "post_id",
                    "status",
                    "title",
                    "slug",
                    "stem",
                    "city_inferred",
                    "cities_added_names",
                    "cats_added_names",
                    "cities_added",
                    "cats_added",
                    "note",
                    "unclear",
                    "needs_update",
                ],
            )

    created_path = REPORTS / "sa_taxonomy_created_terms.csv"
    real_created = [t for t in created_terms if not t.get("dry_run")]
    if real_created:
        write_csv(
            created_path,
            real_created,
            ["term", "taxonomy", "parent", "description", "slug", "id"],
        )
    elif not created_path.exists():
        write_csv(
            created_path,
            [],
            ["term", "taxonomy", "parent", "description", "slug", "id"],
        )
    # else: preserve previously written term IDs (inventory/replan must not wipe)

    # Prefer loaded created-terms CSV for report when this run created none
    report_created = real_created
    if not report_created and created_path.exists():
        report_created = list(csv.DictReader(created_path.open(encoding="utf-8")))

    cities_added_posts = sum(1 for r in rows if r.get("cities_added"))
    cats_added_posts = sum(1 for r in rows if r.get("cats_added"))
    unclear = sum(1 for r in rows if r.get("unclear"))
    report_path = REPORTS / "sa_taxonomy_final_report.md"
    # Inventory-only: keep prior apply counts if present in fast_state/state
    report_updated = updated if not dry else 0
    fast_state = REPORTS / "fast_state.json"
    if dry and fast_state.exists():
        try:
            report_updated = int(json.loads(fast_state.read_text()).get("updated") or 0)
        except Exception:  # noqa: BLE001
            report_updated = 0
    write_final_report(
        report_path,
        scanned=len(posts),
        updated=report_updated,
        terms_created=len(report_created),
        unclear=unclear,
        created_terms=report_created,
        errors=errors,
        publish_n=publish_n,
        draft_n=draft_n,
        cities_added_posts=cities_added_posts,
        cats_added_posts=cats_added_posts,
    )

    # Always sync copies to store docs when applying
    if args.phase in ("apply", "all", "rescan") and not args.dry_run:
        sync_docs(audit_path, changes_path, created_path, report_path)
    elif args.phase == "inventory":
        sync_docs(audit_path, changes_path, created_path, report_path)

    STATE.write_text(
        json.dumps(
            {
                "scanned": len(posts),
                "updated": updated,
                "terms_created": len([t for t in created_terms if not t.get("dry_run")]),
                "unclear": unclear,
                "errors": len(errors),
                "phase": args.phase,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    print("done", STATE.read_text())


if __name__ == "__main__":
    main()
