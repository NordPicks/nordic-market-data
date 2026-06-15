#!/usr/bin/env python3
"""Export NordPicks catalyst classifications to nordic_catalysts.csv.

Catalysts are NordPicks's classification of PUBLIC MFN regulatory disclosures
(mfn.se). Output uses public identifiers only (ISIN/ticker/exchange) + NordPicks's
own event_type/priority_score/slug. DERIVED-ONLY ALLOWLIST: this script selects
only these columns — never prices, vendor fundamentals, or analyst estimates.

Run on a host with DB access (Ubuntu pipeline box):
  P=$(grep NORDIC_MYSQL_PASS .env.local | cut -d= -f2) python3 export_catalysts.py > nordic_catalysts.csv
"""
import csv
import os
import sys

import mysql.connector

ALLOWED_COLUMNS = ["isin", "ticker", "exchange", "event_type", "event_date", "priority_score", "slug"]
NORDIC = ("OL", "ST", "CO", "HE")

QUERY = """
    SELECT s.isin, s.ticker, s.exchange, e.event_type, e.event_date, e.priority_score, e.slug
    FROM ns_catalyst_events e
    JOIN ns_stocks s ON s.stock_id = e.stock_id
    WHERE e.published = 1 AND s.exchange IN ('OL','ST','CO','HE')
    ORDER BY e.event_date DESC, e.priority_score DESC
"""


def main():
    conn = mysql.connector.connect(
        host="153.92.15.11", port=3306, user="u560311957_screener",
        password=os.environ["P"], database="u560311957_screener", charset="utf8mb4")
    cur = conn.cursor()
    cur.execute(QUERY)
    w = csv.writer(sys.stdout)
    w.writerow(ALLOWED_COLUMNS)
    for row in cur.fetchall():
        w.writerow(row)
    conn.close()


if __name__ == "__main__":
    main()
