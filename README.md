# nordic-market-data

**Open, clean, developer-friendly reference data for the Nordic stock market** — Oslo Børs (OL),
Nasdaq Stockholm (ST), Nasdaq Copenhagen (CO) and Nasdaq Helsinki (HE).

What ESMA FIRDS would be if it were usable: a deduplicated Nordic subset enriched with open legal-entity
data and original corporate-catalyst classifications. Maintained by [NordPicks](https://nordpicks.com).

## What's here

| File | Rows | Source | What it is |
|---|---|---|---|
| `data/nordic_catalysts.csv` | 97 | NordPicks ⟵ MFN | Recent Nordic corporate disclosures classified + scored by NordPicks |
| `data/nordic_entities.csv` | 35 | GLEIF (CC0) | Legal-entity reference for issuers: LEI, legal name, country, jurisdiction, status |
| `data/nordic_listings.csv` | _v0.2_ | ESMA FIRDS | Instruments on Nordic regulated venues (ISIN, MIC, name, CFI, issuer LEI). **Coming in v0.2** — reuse licence verified; build script in `scripts/`. |

This is **v0.1** (catalysts + entities). All identifiers are public (ISIN, LEI, MIC). No proprietary
market-data vendor content is redistributed.

## Why this exists

Clean, open Nordic equity reference data doesn't exist anywhere — ESMA FIRDS is an authoritative but
unwieldy regulatory dump, and most "stock data" datasets are US-centric. This fills that gap. The
corporate-catalyst layer is original work: NordPicks classifies public regulatory disclosures
(post-earnings, M&A, capital markets events) for Nordic small-caps that **mainstream analysts ignore**
— see the live tracker at **[Nordic small-cap catalysts](https://nordpicks.com/no/catalysts/)**.

For the analysis behind it — including how much of the Nordic market has zero analyst coverage — see
NordPicks's methodology and reports at [nordpicks.com](https://nordpicks.com). <!-- + zero-coverage report URL when live -->

## Use it

```python
import pandas as pd
entities = pd.read_csv("data/nordic_entities.csv")
catalysts = pd.read_csv("data/nordic_catalysts.csv")
# join catalysts to issuer entity via ISIN -> (GLEIF) LEI
```

## Sources & licence

- **Listings:** [ESMA FIRDS](https://www.esma.europa.eu/) — official EU MiFID II reference data.
- **Entities:** [GLEIF](https://www.gleif.org/en/about/open-data) — LEI data, **CC0 / public domain**.
- **Catalysts:** NordPicks's classification of public [MFN](https://mfn.se) regulatory disclosures.

Data in this repo is released under **[CC BY 4.0](LICENSE)** — free to use, including commercially,
**with attribution**:

> Data: NordPicks — https://nordpicks.com (CC BY 4.0). Sources: GLEIF (CC0); ESMA FIRDS.

Code (scripts, notebooks) is **[MIT](LICENSE-CODE)**.

> This dataset is curated, filtered and classified by NordPicks — the source data is transformed,
> not reproduced verbatim. NordPicks is **not affiliated with or endorsed by** ESMA or GLEIF.
> ESMA register material is reused per ESMA's reuse terms (source acknowledged; transformation stated).

## Rebuild it yourself

```bash
python3 scripts/export_catalysts.py        # NordPicks catalysts (requires DB access)
python3 scripts/enrich_entities_gleif.py data/nordic_catalysts.csv data/nordic_entities.csv
python3 scripts/build_listings_firds.py    # ESMA FIRDS Nordic subset
```

See [`notebooks/build_nordic_universe.ipynb`](notebooks/build_nordic_universe.ipynb) for the full,
reproducible pipeline and [`METHODOLOGY.md`](METHODOLOGY.md) for field definitions.
