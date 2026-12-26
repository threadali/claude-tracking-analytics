#!/usr/bin/env python3
"""Lay platform claims beside real sales, or credit click paths under several models.

Usage
    python attribution.py claims --orders 500 --revenue 60000 --new 380 --rows "Meta=9000,310,95" "Google Ads=6000,280,205"
    python attribution.py paths paths.csv

claims takes Name=spend,claimed orders,last click orders for each platform.
paths takes a CSV with the columns path, conversions and value. Channels in a
path are separated by >, first touch on the left. Standard library only.
"""
import argparse
import csv
import sys
from collections import defaultdict


def claims(a):
    rows = []
    for item in a.rows:
        name, _, rest = item.rpartition("=")
        parts = rest.split(",")
        if not name or len(parts) != 3:
            raise ValueError(f'"{item}" needs the form Name=spend,claimed,lastclick')
        rows.append((name, *map(float, parts)))
    if a.orders <= 0:
        raise ValueError("orders must be above zero")
    aov = a.revenue / a.orders
    spend, claimed = sum(r[1] for r in rows), sum(r[2] for r in rows)
    print(f"{'Platform':14} {'Spend':>9} {'Claimed':>8} {'Last click':>11} {'Cost, claimed':>14} {'Cost, last click':>17}")
    for name, s, c, l in rows:
        cc = f"{s / c:,.2f}" if c else "n/a"
        cl = f"{s / l:,.2f}" if l else "n/a"
        print(f"{name[:14]:14} {s:>9,.0f} {c:>8,.0f} {l:>11,.0f} {cc:>14} {cl:>17}")
    print()
    print(f"Real orders          {a.orders:,.0f}, average value {aov:,.2f}")
    print(f"Claims added up      {claimed:,.0f}, {claimed / a.orders:.0%} of real orders")
    if spend:
        print(f"Revenue over spend   {a.revenue / spend:.2f}")
    if a.new:
        print(f"Spend for each new customer  {spend / a.new:,.2f}")
    if a.margin:
        print(f"Break even revenue over spend at {a.margin:.0f}% margin  {100 / a.margin:.2f}")
    if claimed > a.orders:
        print("Reading              The claims cannot all be true. At least "
              f"{claimed - a.orders:,.0f} claims have no order of their own.")
    else:
        print("Reading              The claims fit inside real orders. That does not prove them.")


def paths(a):
    models = {m: defaultdict(float) for m in ("First", "Last", "Linear", "Position")}
    total = solo = 0.0
    seen = defaultdict(float)
    with open(a.file, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            steps = [s.strip() for s in r["path"].split(">") if s.strip()]
            n = float(r["conversions"])
            if not steps:
                continue
            total += n
            solo += n if len(steps) == 1 else 0
            for s in set(steps):
                seen[s] += n
            models["First"][steps[0]] += n
            models["Last"][steps[-1]] += n
            k = len(steps)
            for i, s in enumerate(steps):
                models["Linear"][s] += n / k
                w = 1 / k if k <= 2 else 0.4 if i in (0, k - 1) else 0.2 / (k - 2)
                models["Position"][s] += n * w
    if not total:
        raise ValueError("no conversions found")
    print(f"{'Channel':18}" + "".join(f"{m:>10}" for m in models) + f"{'In path':>10}  Role")
    for ch in sorted(seen, key=lambda c: -models["Linear"][c]):
        f, l = models["First"][ch], models["Last"][ch]
        role = "starts" if f > l * 1.25 else "closes" if l > f * 1.25 else "both"
        print(f"{ch[:18]:18}" + "".join(f"{models[m][ch]:>10,.1f}" for m in models) + f"{seen[ch] / total:>10.0%}  {role}")
    print()
    print(f"Conversions {total:,.0f}, with one touch only {solo / total:.0%}")
    print("Paths hold clicks only. No model here shows what would have happened without a channel.")


def main():
    ap = argparse.ArgumentParser(description="Attribution sums.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("claims")
    c.add_argument("--orders", type=float, required=True)
    c.add_argument("--revenue", type=float, required=True)
    c.add_argument("--new", type=float, default=0)
    c.add_argument("--margin", type=float, default=0, help="gross margin in percent")
    c.add_argument("--rows", nargs="+", required=True)
    p = sub.add_parser("paths")
    p.add_argument("file")
    a = ap.parse_args()
    try:
        claims(a) if a.cmd == "claims" else paths(a)
    except (OSError, ValueError, KeyError) as err:
        print(f"Input problem. {err}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
