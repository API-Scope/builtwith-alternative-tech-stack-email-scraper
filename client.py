#!/usr/bin/env python3
"""Zero-dependency Python client for Tech Stack Detector (BuiltWith Alt) & Bulk MX Email Enricher.

Usage:
    export APIFY_TOKEN="apify_api_..."
    python client.py --domains gymshark.com,allbirds.com
"""

from __future__ import annotations

import argparse
import json
import os
import urllib.request
from typing import Any

ACTOR_ID = "api_scope~contact-details-tech-stack-scraper"
STANDBY_URL = "https://api-scope--contact-details-tech-stack-scraper.apify.actor"


def enrich_domains(
    token: str,
    domains: list[str],
    fetch_contact_page: bool = True,
    only_active: bool = False,
    force_live: bool = False,
    only_new: bool = False,
    state_key: str = "default",
    use_standby: bool = True,
) -> list[dict[str, Any]]:
    payload = {
        "domains": domains,
        "fetch_contact_page": fetch_contact_page,
        "only_active": only_active,
        "force_live": force_live,
        "only_new": only_new,
        "state_key": state_key,
    }
    if use_standby:
        req = urllib.request.Request(
            STANDBY_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=90) as resp:
            return json.loads(resp.read().decode("utf-8")).get("items") or []

    url = f"https://api.apify.com/v2/acts/{ACTOR_ID}/run-sync-get-dataset-items?token={token}"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=240) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    ap = argparse.ArgumentParser(description="Detect 55+ tech stack tools & extract DNS MX-verified emails ($0 if no contact found).")
    ap.add_argument("--domains", required=True, help="Comma-separated domains or URLs (up to 2,500)")
    ap.add_argument("--only-active", action="store_true")
    ap.add_argument("--force-live", action="store_true", help="Bypass 14-day pre-indexed cache")
    ap.add_argument("--only-new", action="store_true")
    ap.add_argument("--batch", action="store_true")
    args = ap.parse_args()

    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        raise SystemExit("Set APIFY_TOKEN first (free trial at https://apify.com/api_scope/contact-details-tech-stack-scraper)")

    rows = enrich_domains(
        token=token,
        domains=[d.strip() for d in args.domains.split(",") if d.strip()],
        only_active=args.only_active,
        force_live=args.force_live,
        only_new=args.only_new,
        use_standby=not args.batch,
    )
    print(json.dumps(rows, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
