#!/usr/bin/env python3
"""Build nordic_entities.csv by enriching ISINs via the GLEIF API (CC0 data).

GLEIF's ISIN filter returns the LEI + Level-1 entity reference data for each ISIN.
Source: https://api.gleif.org (CC0 / public domain). No Yahoo/yfinance involved.

Usage: python3 enrich_entities_gleif.py <isin_source.csv> <out.csv>
  Reads the `isin` column from the source CSV, dedups, queries GLEIF in batches,
  writes lei, legal_name, country, jurisdiction, entity_status, hq_region.
"""
import csv
import json
import sys
import time
import urllib.parse
import urllib.request

API = "https://api.gleif.org/api/v1/lei-records"
BATCH = 50  # GLEIF accepts comma-separated ISINs; keep batches modest


def fetch(isins):
    q = urllib.parse.urlencode({"filter[isin]": ",".join(isins), "page[size]": len(isins)})
    req = urllib.request.Request(f"{API}?{q}", headers={"Accept": "application/vnd.api+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r).get("data", [])


def main(src, out):
    with open(src) as f:
        isins = sorted({row["isin"].strip() for row in csv.DictReader(f) if row.get("isin", "").strip()})
    print(f"unique ISINs to enrich: {len(isins)}")
    rows = []
    for i in range(0, len(isins), BATCH):
        batch = isins[i:i + BATCH]
        for rec in fetch(batch):
            a = rec["attributes"]
            e = a.get("entity", {})
            addr = e.get("legalAddress", {})
            rows.append({
                "lei": a.get("lei", ""),
                "legal_name": (e.get("legalName") or {}).get("name", ""),
                "country": addr.get("country", ""),
                "jurisdiction": e.get("jurisdiction", ""),
                "entity_status": e.get("status", ""),
                "hq_region": (e.get("headquartersAddress") or {}).get("region", ""),
            })
        print(f"  {min(i + BATCH, len(isins))}/{len(isins)} done, {len(rows)} entities so far")
        time.sleep(0.3)  # be polite to the public API
    rows.sort(key=lambda x: x["legal_name"])
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["lei", "legal_name", "country", "jurisdiction", "entity_status", "hq_region"])
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {len(rows)} rows -> {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
