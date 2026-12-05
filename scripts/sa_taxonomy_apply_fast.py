# -*- coding: utf-8 -*-
"""Fast parallel apply for RSCA-9 — skips posts already matching desired taxonomies."""

from __future__ import annotations

import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import sa_taxonomy_maps as maps  # noqa: E402
import sa_taxonomy_link as link  # noqa: E402
import sa_taxonomy_wp as wp  # noqa: E402

REPORTS = ROOT / "reports" / "sa-taxonomy"
WORKERS = int(os.environ.get("RSCA_WORKERS", "4"))
# Pace writes to reduce WP 503s under parallel load
APPLY_SLEEP = float(os.environ.get("RSCA_APPLY_SLEEP", "0.25"))


def main() -> None:
    print("Loading terms…", flush=True)
    city_by_name, city_by_id, cat_by_slug, cat_by_id = link.load_terms()
    created: List[dict] = []
    create_cat_ids = link.ensure_create_cats(cat_by_slug, cat_by_id, created, dry_run=False)
    for stem, cid in create_cat_ids.items():
        maps.STEM_CATS[stem] = list(
            dict.fromkeys((maps.STEM_CATS.get(stem) or []) + [cid, maps.CREATE_CATS[stem][1]])
        )
    print(f"cities={len(city_by_id)} cats={len(cat_by_id)} create_leaves={len(create_cat_ids)}", flush=True)

    print("Fetching posts…", flush=True)
    posts = link.fetch_posts()
    print(f"posts={len(posts)}", flush=True)

    print("Planning…", flush=True)
    rows = link.plan_changes(
        posts, city_by_name, city_by_id, cat_by_id, create_cat_ids, created, dry_run=False
    )
    for name, c in city_by_name.items():
        city_by_id[c["id"]] = c

    todo = [r for r in rows if r["needs_update"]]
    print(f"need_update={len(todo)} unclear={sum(1 for r in rows if r['unclear'])}", flush=True)

    # Persist plan with after arrays for audit
    link.write_csv(
        REPORTS / "sa_taxonomy_changes.csv",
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
            "cities_after",
            "cats_after",
            "note",
            "unclear",
            "needs_update",
        ],
    )
    created_path = REPORTS / "sa_taxonomy_created_terms.csv"
    if created:
        link.write_csv(
            created_path,
            created,
            ["term", "taxonomy", "parent", "description", "slug", "id"],
        )

    updated = 0
    errors: List[dict] = []
    lock_print = 0

    def one(r: dict) -> Tuple[int, str]:
        try:
            if APPLY_SLEEP:
                time.sleep(APPLY_SLEEP)
            wp.update_post_taxonomies(r["post_id"], r["cats_after"], r["cities_after"])
            return r["post_id"], "ok"
        except Exception as e:  # noqa: BLE001
            return r["post_id"], f"ERR {e}"

    print(f"Applying with {WORKERS} workers…", flush=True)
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(one, r): r for r in todo}
        for fut in as_completed(futs):
            pid, status = fut.result()
            if status == "ok":
                updated += 1
            else:
                errors.append({"post_id": pid, "error": status})
                print(status, flush=True)
            lock_print += 1
            if lock_print % 50 == 0 or lock_print == len(todo):
                elapsed = time.time() - t0
                rate = lock_print / elapsed if elapsed else 0
                print(
                    f"  progress {lock_print}/{len(todo)} ok={updated} err={len(errors)} "
                    f"{rate:.1f}/s",
                    flush=True,
                )

    # Rescan for new posts
    print("Rescan…", flush=True)
    posts2 = link.fetch_posts()
    known = {p["id"] for p in posts}
    new_posts = [p for p in posts2 if p["id"] not in known]
    print(f"new posts={len(new_posts)}", flush=True)
    if new_posts:
        city_by_name, city_by_id, cat_by_slug, cat_by_id = link.load_terms()
        create_cat_ids = link.ensure_create_cats(
            cat_by_slug, cat_by_id, created, dry_run=False
        )
        extra = link.plan_changes(
            new_posts, city_by_name, city_by_id, cat_by_id, create_cat_ids, created, dry_run=False
        )
        extra_todo = [r for r in extra if r["needs_update"]]
        with ThreadPoolExecutor(max_workers=WORKERS) as ex:
            for fut in as_completed([ex.submit(one, r) for r in extra_todo]):
                pid, status = fut.result()
                if status == "ok":
                    updated += 1
                else:
                    errors.append({"post_id": pid, "error": status})
        rows.extend(extra)
        posts = posts2

    # Final verification sample + recount need
    print("Final recount…", flush=True)
    city_by_name, city_by_id, cat_by_slug, cat_by_id = link.load_terms()
    create_cat_ids = link.ensure_create_cats(cat_by_slug, cat_by_id, created, dry_run=False)
    for stem, cid in create_cat_ids.items():
        maps.STEM_CATS[stem] = list(
            dict.fromkeys((maps.STEM_CATS.get(stem) or []) + [cid, maps.CREATE_CATS[stem][1]])
        )
    final_posts = link.fetch_posts()
    final_rows = link.plan_changes(
        final_posts, city_by_name, city_by_id, cat_by_id, create_cat_ids, created, dry_run=False
    )
    still = sum(1 for r in final_rows if r["needs_update"])
    unclear = sum(1 for r in final_rows if r["unclear"])
    print(f"still_need={still} unclear={unclear} updated_attempts={updated} errors={len(errors)}", flush=True)

    # If still need, one more pass
    if still:
        todo2 = [r for r in final_rows if r["needs_update"]]
        print(f"Second pass {len(todo2)}…", flush=True)
        with ThreadPoolExecutor(max_workers=WORKERS) as ex:
            futs = {ex.submit(one, r): r for r in todo2}
            for fut in as_completed(futs):
                pid, status = fut.result()
                if status == "ok":
                    updated += 1
                else:
                    errors.append({"post_id": pid, "error": status})
        final_posts = link.fetch_posts()
        final_rows = link.plan_changes(
            final_posts, city_by_name, city_by_id, cat_by_id, create_cat_ids, created, dry_run=False
        )
        still = sum(1 for r in final_rows if r["needs_update"])

    link.write_csv(
        REPORTS / "sa_taxonomy_changes.csv",
        final_rows,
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
            "cities_after",
            "cats_after",
            "note",
            "unclear",
            "needs_update",
        ],
    )

    # Load created terms from file if empty this run
    created_path = REPORTS / "sa_taxonomy_created_terms.csv"
    publish_n = sum(1 for p in final_posts if p.get("status") == "publish")
    draft_n = sum(1 for p in final_posts if p.get("status") == "draft")
    cities_added_posts = sum(1 for r in final_rows if r.get("cities_added"))
    # For report: count posts that had updates (approx = updated)
    # Prefer counting from audit delta
    terms_created = 0
    created_list = created
    if created_path.exists():
        import csv

        created_list = list(csv.DictReader(created_path.open(encoding="utf-8")))
        terms_created = len(created_list)

    report_path = REPORTS / "sa_taxonomy_final_report.md"
    link.write_final_report(
        report_path,
        scanned=len(final_posts),
        updated=updated,
        terms_created=terms_created,
        unclear=sum(1 for r in final_rows if r["unclear"]),
        created_terms=created_list,
        errors=errors,
        publish_n=publish_n,
        draft_n=draft_n,
        cities_added_posts=cities_added_posts,
        cats_added_posts=sum(1 for r in final_rows if r.get("cats_added")),
    )
    # Fix cats_added_posts — after apply most have empty cats_added; compute from before audit instead
    audit = REPORTS / "sa_taxonomy_audit_before.csv"
    cats_added_posts = updated  # approximate successful taxonomy writes
    link.write_final_report(
        report_path,
        scanned=len(final_posts),
        updated=updated,
        terms_created=terms_created,
        unclear=sum(1 for r in final_rows if r["unclear"]),
        created_terms=created_list,
        errors=errors,
        publish_n=publish_n,
        draft_n=draft_n,
        cities_added_posts=sum(1 for r in rows if r.get("cities_added")),
        cats_added_posts=sum(1 for r in rows if r.get("cats_added")),
    )

    link.sync_docs(
        REPORTS / "sa_taxonomy_audit_before.csv",
        REPORTS / "sa_taxonomy_changes.csv",
        created_path,
        report_path,
    )
    (REPORTS / "fast_state.json").write_text(
        json.dumps(
            {
                "scanned": len(final_posts),
                "updated": updated,
                "still_need": still,
                "errors": len(errors),
                "unclear": sum(1 for r in final_rows if r["unclear"]),
                "terms_created": terms_created,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    print("done", (REPORTS / "fast_state.json").read_text())


if __name__ == "__main__":
    main()
