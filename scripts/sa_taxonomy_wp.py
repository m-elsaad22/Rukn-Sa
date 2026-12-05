# -*- coding: utf-8 -*-
"""WordPress REST helpers for SA taxonomy linking (RSCA-9)."""

from __future__ import annotations

import base64
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional, Tuple

BASE = os.environ.get("WP_BASE", "https://www.rukn-eltatawer.com/sa/wp-json")
WP_USER = os.environ.get("WP_USER", "cursor")
WP_APP_PASSWORD = os.environ.get("WP_APP_PASSWORD", "")


def _auth_header() -> str:
    if not WP_APP_PASSWORD:
        raise RuntimeError("Set WP_APP_PASSWORD in the environment.")
    token = base64.b64encode(f"{WP_USER}:{WP_APP_PASSWORD}".encode()).decode()
    return f"Basic {token}"


def request(
    method: str,
    path: str,
    params: Optional[Dict] = None,
    body: Optional[Dict] = None,
    retries: int = 8,
) -> Tuple[Any, Dict[str, str]]:
    q = ("?" + urllib.parse.urlencode(params, doseq=True)) if params else ""
    url = BASE + path + q
    data = None
    headers = {
        "Authorization": _auth_header(),
        "Accept": "application/json",
        "User-Agent": "rukn-sa-taxonomy-rs9/1.1",
    }
    if body is not None:
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = "application/json; charset=utf-8"
    last_err: Exception | None = None
    for attempt in range(retries):
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                raw = resp.read()
                payload = json.loads(raw.decode("utf-8")) if raw else None
                return payload, {k: v for k, v in resp.headers.items()}
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", "replace")
            last_err = RuntimeError(f"HTTP {e.code} {method} {path}: {err_body[:500]}")
            if e.code in (429, 500, 502, 503, 504) and attempt < retries - 1:
                # Cap backoff; add jitter-ish stagger via attempt factor
                time.sleep(min(2 ** attempt, 32) + 0.25 * attempt)
                continue
            raise last_err
        except Exception as e:  # noqa: BLE001
            last_err = e
            if attempt < retries - 1:
                time.sleep(min(2 ** attempt, 32) + 0.25 * attempt)
                continue
            raise
    raise last_err  # type: ignore[misc]


def fetch_all(endpoint: str, params: Optional[Dict] = None) -> List[dict]:
    out: List[dict] = []
    page = 1
    base_params = dict(params or {})
    base_params.setdefault("per_page", 100)
    while True:
        p = dict(base_params)
        p["page"] = page
        data, headers = request("GET", f"/wp/v2/{endpoint}", p)
        if not data:
            break
        out.extend(data)
        total_pages = int(headers.get("X-WP-TotalPages", 1))
        if page >= total_pages:
            break
        page += 1
        time.sleep(0.08)
    return out


def create_term(
    taxonomy_rest: str,
    name: str,
    slug: str,
    description: str = "",
    parent: int = 0,
) -> dict:
    body: Dict[str, Any] = {"name": name, "slug": slug, "description": description}
    if parent:
        body["parent"] = parent
    data, _ = request("POST", f"/wp/v2/{taxonomy_rest}", body=body)
    return data


def update_post_taxonomies(post_id: int, categories: List[int], cities: List[int]) -> dict:
    body = {"categories": categories, "cities": cities}
    data, _ = request("POST", f"/wp/v2/posts/{post_id}", body=body)
    return data
