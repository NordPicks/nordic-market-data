# Methodology

How each dataset is built, every field defined, and the provenance/licence boundary. A reviewer or
journalist can reproduce all of it from the open sources below — no proprietary vendor data is used.

## Provenance boundary (important)
This repository contains **only** open-sourced reference data and NordPicks's own classifications:
- **ESMA FIRDS** (listings) — official EU regulatory reference data.
- **GLEIF** (entities) — CC0 / public domain.
- **NordPicks catalysts** — original classification of **public** MFN regulatory disclosures.

It deliberately contains **no** market-data-vendor content: no price/OHLCV series, no vendor
fundamentals, no third-party analyst estimates or target prices. Identifiers used (ISIN, LEI, MIC,
exchange code, ticker symbol) are public reference identifiers.

## `nordic_listings.csv` — from ESMA FIRDS
- **Source:** ESMA Financial Instruments Reference Data System (FIRDS) full reference files (weekly).
- **Build:** `scripts/build_listings_firds.py` downloads the latest full file, filters to Nordic
  regulated-market MICs (Oslo, Stockholm, Copenhagen, Helsinki and their segment MICs), keeps equity
  instruments, deduplicates per ISIN, and selects: `isin, mic, venue_name, instrument_name, cfi,
  issuer_lei, first_trade_date`.
- **Licence (verified 2026-06-15):** ESMA register reuse is **authorized** provided the source is
  acknowledged, transformation is stated explicitly, and no ESMA endorsement is implied — all of which
  this repo does. Source: ESMA Registers legal notice (registers.esma.europa.eu/publication/legalNoticePage).
- **Status:** build script written; full generation ships in **v0.2** (heavy multi-hundred-MB FIRDS
  pull). v0.1 = entities + catalysts. NordPicks transforms FIRDS (Nordic subset, dedup, field
  selection) — not a verbatim reproduction.

## `nordic_entities.csv` — from GLEIF (CC0)
- **Source:** GLEIF API (`api.gleif.org`), `filter[isin]` → LEI + Level-1 entity reference data.
- **Build:** `scripts/enrich_entities_gleif.py` reads ISINs, queries GLEIF in batches, writes:
  - `lei` — Legal Entity Identifier (ISO 17442).
  - `legal_name` — registered legal name.
  - `country` / `jurisdiction` — legal-address country / formation jurisdiction (ISO 3166).
  - `entity_status` — GLEIF status (ACTIVE / INACTIVE).
  - `hq_region` — headquarters region subdivision where published.
- **Match rate (this build):** 35 of 43 unique catalyst ISINs resolved to a GLEIF record. Unmatched
  ISINs (~19%) typically lack an ISIN→LEI mapping in GLEIF or are foreign-domiciled secondary listings;
  they are simply absent from this file (not fabricated).
- **Licence:** CC0 — redistributable without restriction.

## `nordic_catalysts.csv` — NordPicks classification of public disclosures
- **Source:** public regulatory disclosures via [MFN](https://mfn.se) RSS (regulatory + IR feeds).
  NordPicks ingests, deduplicates, and classifies them; this is NordPicks's original analytical output.
- **Fields:**
  - `isin`, `ticker`, `exchange` — public identifiers for the disclosing company.
  - `event_type` — NordPicks classification (e.g. `disclosure`, earnings, capital-markets event).
  - `event_date` — disclosure date.
  - `priority_score` — NordPicks's relevance score (higher = more likely a tradable catalyst);
    blank where a score has not yet been assigned to a very recent disclosure.
  - `slug` — stable identifier used on nordpicks.com.
- **Scope:** Nordic-listed companies (OL/ST/CO/HE) only — the niche this dataset is about.
- **Licence:** CC BY 4.0 (NordPicks's classification; attribution to nordpicks.com required).

## Refresh
FIRDS publishes weekly; GLEIF is continuously current; catalysts update as disclosures arrive.
This repo refreshes **monthly** (regenerate + commit) to stay current without churn.

## What this dataset is NOT
- Not investment advice. Not a price feed. Not a substitute for official exchange data.
- `priority_score` is a heuristic relevance signal, not a forecast.
