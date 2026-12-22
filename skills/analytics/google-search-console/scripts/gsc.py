#!/usr/bin/env python3
"""Google Search Console helper: sites, search analytics, URL inspection, sitemaps.

Auth (first match wins):
  1. GSC_SERVICE_ACCOUNT_FILE or GOOGLE_APPLICATION_CREDENTIALS -> service account JSON key.
     Add the service account's client_email as a user on the Search Console property.
  2. Application Default Credentials, e.g.
     gcloud auth application-default login --scopes=https://www.googleapis.com/auth/webmasters,https://www.googleapis.com/auth/cloud-platform

Property: --site or GSC_SITE_URL, e.g. "sc-domain:example.com" or "https://www.example.com/".

Install: pip install google-api-python-client google-auth

Examples:
  python gsc.py sites
  python gsc.py query --start 2026-01-01 --end 2026-01-28 --dims query,page --out gsc.csv
  python gsc.py query --dims page --filter page:contains:/blog/ --limit 500
  python gsc.py inspect https://www.example.com/blog/post-a https://www.example.com/blog/post-b
  python gsc.py sitemaps
  python gsc.py submit-sitemap https://www.example.com/sitemap.xml
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import sys
from typing import Any

READ_SCOPE = "https://www.googleapis.com/auth/webmasters.readonly"
WRITE_SCOPE = "https://www.googleapis.com/auth/webmasters"


def service(write: bool = False) -> Any:
    try:
        import google.auth
        from google.oauth2 import service_account
        from googleapiclient.discovery import build
    except ImportError:
        sys.exit("Missing packages: pip install google-api-python-client google-auth")
    scopes = [WRITE_SCOPE if write else READ_SCOPE]
    key = os.environ.get("GSC_SERVICE_ACCOUNT_FILE") or os.environ.get("GOOGLE_APPLICATION_CREDENTIALS")
    if key:
        creds = service_account.Credentials.from_service_account_file(key, scopes=scopes)
    else:
        creds, _ = google.auth.default(scopes=scopes)
    return build("searchconsole", "v1", credentials=creds, cache_discovery=False)


def site_arg(args: argparse.Namespace) -> str:
    site = args.site or os.environ.get("GSC_SITE_URL")
    if not site:
        sys.exit("Set --site or GSC_SITE_URL (e.g. sc-domain:example.com)")
    return site


def write_rows(rows: list[dict[str, Any]], out: str | None) -> None:
    if not rows:
        print("No rows.")
        return
    if out:
        with open(out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
        print(f"Wrote {len(rows)} rows to {out}")
    else:
        print(json.dumps(rows, indent=2))


def cmd_sites(args: argparse.Namespace) -> None:
    res = service().sites().list().execute()
    write_rows(res.get("siteEntry", []), args.out)


def cmd_query(args: argparse.Namespace) -> None:
    end = args.end or (dt.date.today() - dt.timedelta(days=3)).isoformat()
    start = args.start or (dt.date.fromisoformat(end) - dt.timedelta(days=27)).isoformat()
    dims = [d for d in args.dims.split(",") if d]
    body: dict[str, Any] = {
        "startDate": start,
        "endDate": end,
        "dimensions": dims,
        "type": args.type,
        "dataState": args.data_state,
    }
    if args.filter:
        filters = []
        for spec in args.filter:
            dim, op, expr = spec.split(":", 2)
            filters.append({"dimension": dim, "operator": op, "expression": expr})
        body["dimensionFilterGroups"] = [{"groupType": "and", "filters": filters}]
    svc, site, rows, start_row = service(), site_arg(args), [], 0
    while len(rows) < args.limit:
        body["rowLimit"] = min(25000, args.limit - len(rows))
        body["startRow"] = start_row
        batch = svc.searchanalytics().query(siteUrl=site, body=body).execute().get("rows", [])
        for r in batch:
            row = dict(zip(dims, r.get("keys", [])))
            row.update(
                clicks=r["clicks"],
                impressions=r["impressions"],
                ctr=round(r["ctr"], 4),
                position=round(r["position"], 2),
            )
            rows.append(row)
        if len(batch) < body["rowLimit"]:
            break
        start_row += len(batch)
    print(f"{site} {start}..{end} dims={dims or 'none'}", file=sys.stderr)
    write_rows(rows, args.out)


def cmd_inspect(args: argparse.Namespace) -> None:
    svc, site, rows = service(), site_arg(args), []
    for url in args.urls:
        body = {"inspectionUrl": url, "siteUrl": site, "languageCode": "en-US"}
        res = svc.urlInspection().index().inspect(body=body).execute()
        idx = res.get("inspectionResult", {}).get("indexStatusResult", {})
        rows.append(
            {
                "url": url,
                "verdict": idx.get("verdict"),
                "coverageState": idx.get("coverageState"),
                "robotsTxtState": idx.get("robotsTxtState"),
                "indexingState": idx.get("indexingState"),
                "lastCrawlTime": idx.get("lastCrawlTime"),
                "googleCanonical": idx.get("googleCanonical"),
                "userCanonical": idx.get("userCanonical"),
                "pageFetchState": idx.get("pageFetchState"),
            }
        )
    write_rows(rows, args.out)


def cmd_sitemaps(args: argparse.Namespace) -> None:
    res = service().sitemaps().list(siteUrl=site_arg(args)).execute()
    rows = [
        {
            "path": s.get("path"),
            "lastSubmitted": s.get("lastSubmitted"),
            "lastDownloaded": s.get("lastDownloaded"),
            "isPending": s.get("isPending"),
            "warnings": s.get("warnings"),
            "errors": s.get("errors"),
        }
        for s in res.get("sitemap", [])
    ]
    write_rows(rows, args.out)


def cmd_submit_sitemap(args: argparse.Namespace) -> None:
    service(write=True).sitemaps().submit(siteUrl=site_arg(args), feedpath=args.feedpath).execute()
    print(f"Submitted {args.feedpath}")


def main() -> None:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--site", help="Property, e.g. sc-domain:example.com (default: $GSC_SITE_URL)")
    common.add_argument("--out", help="Write CSV here instead of printing JSON")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("sites", parents=[common], help="List properties the credentials can access").set_defaults(fn=cmd_sites)

    q = sub.add_parser("query", parents=[common], help="Search analytics (clicks, impressions, CTR, position)")
    q.add_argument("--start", help="YYYY-MM-DD (default: 28 days before --end)")
    q.add_argument("--end", help="YYYY-MM-DD (default: 3 days ago)")
    q.add_argument("--dims", default="query", help="Comma list: query,page,country,device,date,searchAppearance")
    q.add_argument("--type", default="web", choices=["web", "image", "video", "news", "discover", "googleNews"])
    q.add_argument("--filter", action="append", help="dimension:operator:expression, operator = contains|equals|notContains|notEquals|includingRegex|excludingRegex")
    q.add_argument("--data-state", default="final", choices=["final", "all"])
    q.add_argument("--limit", type=int, default=1000)
    q.set_defaults(fn=cmd_query)

    i = sub.add_parser("inspect", parents=[common], help="URL Inspection: index status per URL")
    i.add_argument("urls", nargs="+")
    i.set_defaults(fn=cmd_inspect)

    sub.add_parser("sitemaps", parents=[common], help="List submitted sitemaps").set_defaults(fn=cmd_sitemaps)

    s = sub.add_parser("submit-sitemap", parents=[common], help="Submit a sitemap URL (write scope)")
    s.add_argument("feedpath")
    s.set_defaults(fn=cmd_submit_sitemap)

    args = p.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
