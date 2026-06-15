#!/usr/bin/env python3
"""Build nordic_listings.csv from ESMA FIRDS (official EU MiFID II reference data).

FIRDS publishes weekly "full" reference files (ZIP of XML) covering every instrument
admitted to trading on EU/EEA regulated venues — including Oslo, Stockholm, Copenhagen
and Helsinki. This script downloads the latest full file, filters to Nordic regulated-market
MICs, keeps equity instruments, dedups per ISIN, and writes the clean subset.

⚠ PRE-PUBLISH GATE: confirm ESMA FIRDS reuse terms before publishing the generated file.
GLEIF (entities) is already confirmed CC0; ESMA's reuse terms must be verified for redistribution.
If reuse is restricted, do NOT publish nordic_listings.csv — entities + catalysts stand alone.

Approach (build on ESMA's official tooling):
  pip install esma-data-py   # github.com/European-Securities-Markets-Authority/esma_data_py
  - query FIRDS full files via ESMA register
  - parse FULINS_* XML, filter TradgVnRltdAttrbts/MktId in NORDIC_MICS
  - dedup by ISIN, select fields below

This is intentionally a documented skeleton — the full pull runs at publish time (step 4 of the
dataset spec), after the licence gate. It is NOT run during the local review build.
"""
import csv
import sys

# Regulated-market MICs for the four Nordic exchanges (operating + key segment MICs).
NORDIC_MICS = {
    "XOSL", "MERK",          # Oslo Børs / Merkur (NO)
    "XSTO", "FNSE",          # Nasdaq Stockholm / First North (SE)
    "XCSE", "FNDK",          # Nasdaq Copenhagen / First North (DK)
    "XHEL", "FNFI",          # Nasdaq Helsinki / First North (FI)
}
FIELDS = ["isin", "mic", "venue_name", "instrument_name", "cfi", "issuer_lei", "first_trade_date"]


def build(out_path):
    raise SystemExit(
        "build_listings_firds: deferred to publish time (see header — FIRDS licence gate).\n"
        "Run after verifying ESMA reuse terms. Entities + catalysts are independent of this file."
    )


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "data/nordic_listings.csv")
