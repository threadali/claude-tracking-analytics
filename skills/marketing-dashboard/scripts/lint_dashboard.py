#!/usr/bin/env python3
"""Check a dashboard design sheet before anyone builds it.

Usage
    python lint_dashboard.py sheet.csv

One row for each tile, with the columns
  name, kind, row, definition, source, comparison, good, series, question
  kind        kpi, line, bar, stacked_bar, pie, table, scatter, bullet, gauge, area, combo
  row         position from the top, 1 is the first
  comparison  previous, last_year, target or empty
  good        up, down or empty
  series      number of series or categories shown
  question    compare, trend, share, target, relation, exact
Standard library only.
"""
import csv
import sys
from collections import Counter

FIT = {"compare": {"bar", "table"}, "trend": {"line", "bar"}, "share": {"stacked_bar", "pie", "bar"},
       "target": {"bullet", "kpi", "bar"}, "relation": {"scatter"}, "exact": {"table", "kpi"}}
VANITY = ("impressions", "page views", "pageviews", "followers", "reach", "likes", "hits")


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip())
        return 2
    try:
        with open(argv[1], encoding="utf-8-sig", newline="") as fh:
            tiles = [{(k or "").strip(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(fh)]
        for t in tiles:
            t["n"], t["pos"] = int(t["series"] or 1), int(t["row"] or 0)
            t["name"], t["kind"], t["definition"], t["source"], t["comparison"], t["good"], t["question"]
    except (OSError, KeyError, ValueError) as err:
        print(f"Input problem. {err}")
        return 2
    out = []

    def add(level, where, text):
        out.append((level, where, text))

    kpis = [t for t in tiles if t["kind"] == "kpi"]
    if not 3 <= len(kpis) <= 5:
        add("WARN", "Top row", f"{len(kpis)} KPI tiles. Three to five is a working range.")
    if len(tiles) > 12:
        add("WARN", "Screen", f"{len(tiles)} tiles. Ten or so is what one screen carries. Split by question.")
    if not any(t["kind"] == "line" for t in tiles):
        add("WARN", "Screen", "No trend over time. The reader cannot tell a change from a habit.")
    for t in tiles:
        name, kind = t["name"], t["kind"]
        if not t["definition"]:
            add("ERROR", name, "No definition.")
        if not t["source"]:
            add("ERROR", name, "No source.")
        if kind == "kpi":
            if not t["comparison"]:
                add("ERROR", name, "KPI with no comparison.")
            if not t["good"]:
                add("WARN", name, "Nobody is told whether up is good.")
            if any(v in name.lower() for v in VANITY):
                add("WARN", name, "Top row number that rarely changes a decision.")
        if kind in ("gauge", "combo"):
            add("ERROR", name, "Gauge. Use a bullet bar." if kind == "gauge" else "Two axes on one chart. Split it in two.")
        elif t["question"] in FIT and kind not in FIT[t["question"]]:
            add("WARN", name, f"A {kind.replace('_', ' ')} does not answer a {t['question']} question well.")
        if kind == "pie" and t["n"] > 4:
            add("ERROR", name, f"Pie with {t['n']} parts. Use sorted bars.")
        if kind in ("line", "area") and t["n"] > 7:
            add("ERROR", name, f"{t['n']} lines. Show the top few and grey the rest.")
    for name, n in Counter(t["name"].lower() for t in tiles).items():
        if n > 1:
            add("ERROR", name, f"Appears {n} times.")
    low = [t["name"] for t in kpis if t["pos"] > 1]
    if low:
        add("WARN", "Layout", "KPI below the first row, " + ", ".join(low) + ".")
    out.sort(key=lambda x: x[0] != "ERROR")
    print(f"{'Level':6} {'Tile':26} Finding")
    for level, where, text in out:
        print(f"{level:6} {where[:26]:26} {text}")
    errors = sum(1 for x in out if x[0] == "ERROR")
    print(f"\nTiles {len(tiles)}, errors {errors}, warnings {len(out) - errors}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
