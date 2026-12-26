#!/usr/bin/env python3
"""Check a list of ad platform conversion actions against each other and the backend.

Usage
    python audit_conversions.py actions.csv
    python audit_conversions.py actions.csv --backend order=480 lead=210

Columns. platform, action, outcome, source, role, count, fires_on, value, conversions
  outcome      the real thing it stands for, such as order or lead
  source       platform_tag, ga4_import, server, offline
  role         primary or observe
  count        every or one
  fires_on     success, thank_you_page, click, page_view, crm
  value        yes, no or fixed
  conversions  what the platform reported for the period
Backend numbers are the real totals for the same period. Standard library only.
"""
import argparse
import csv
import sys
from collections import defaultdict

NEEDED = ["platform", "action", "outcome", "source", "role", "count", "fires_on", "value", "conversions"]
ORDERS = {"order", "purchase", "sale"}


def main():
    ap = argparse.ArgumentParser(description="Check ad platform conversion actions.")
    ap.add_argument("file")
    ap.add_argument("--backend", nargs="+", default=[], metavar="OUTCOME=COUNT")
    a = ap.parse_args()
    try:
        with open(a.file, encoding="utf-8-sig", newline="") as fh:
            rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(fh)]
        real = {k.lower(): float(v) for k, _, v in (b.partition("=") for b in a.backend)}
        for r in rows:
            missing = [c for c in NEEDED if c not in r]
            if missing:
                raise ValueError("missing column " + ", ".join(missing))
            for c in NEEDED[2:8]:
                r[c] = r[c].lower()
            r["n"] = float(r["conversions"].replace(",", "") or 0)
    except (OSError, ValueError) as err:
        print(f"Input problem. {err}")
        return 2
    if not rows:
        print("No rows found.")
        return 2
    out = []
    primary = defaultdict(list)
    for r in rows:
        name = f"{r['platform']}, {r['action']}"
        if r["role"] == "primary":
            primary[(r["platform"], r["outcome"])].append(r)
            if r["fires_on"] in ("click", "page_view"):
                out.append(("ERROR", name, f"Bidding chases a {r['fires_on'].replace('_', ' ')}, not a result."))
            if r["n"] == 0:
                out.append(("ERROR", name, "Primary with no conversions in the period. Broken or not needed."))
        if r["fires_on"] == "thank_you_page":
            out.append(("WARN", name, "Fires on a page that can reload. Needs an id or a one time push."))
        if r["outcome"] in ORDERS:
            if r["count"] == "one":
                out.append(("ERROR", name, "Orders counted once for each click. Second orders are lost."))
            if r["value"] != "yes":
                out.append(("ERROR", name, "Order without its real value."))
        elif r["outcome"] == "lead" and r["count"] == "every":
            out.append(("WARN", name, "Leads counted every time. A double send is two leads."))
    platforms = sorted({r["platform"] for r in rows})
    for p in platforms:
        if not any(k[0] == p for k in primary):
            out.append(("ERROR", p, "No primary action. Bidding has nothing to aim at."))
    for (p, outcome), rs in primary.items():
        if len(rs) > 1:
            out.append(("ERROR", p, f"{len(rs)} primary actions for one {outcome}, "
                        + " and ".join(r["action"] for r in rs) + ". Reported results are inflated."))
    out.sort(key=lambda x: (x[0] != "ERROR", x[1]))
    print(f"{'Level':6} {'Where':36} Finding")
    for level, where, text in out:
        print(f"{level:6} {where[:36]:36} {text}")
    if real:
        print()
        print(f"{'Platform':14} {'Outcome':10} {'Claimed':>8} {'Backend':>8} {'Ratio':>6}  Reading")
        for (p, outcome), rs in sorted(primary.items()):
            if real.get(outcome):
                claimed = sum(r["n"] for r in rs)
                ratio = claimed / real[outcome]
                reading = ("Impossible, over counting" if ratio > 1 else
                           "High for one platform, check windows and views" if ratio > 0.7 else "Possible")
                print(f"{p[:14]:14} {outcome[:10]:10} {claimed:>8,.0f} {real[outcome]:>8,.0f} {ratio:>6.0%}  {reading}")
    errors = sum(1 for x in out if x[0] == "ERROR")
    print()
    print(f"Actions {len(rows)}, errors {errors}, warnings {len(out) - errors}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
