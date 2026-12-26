#!/usr/bin/env python3
"""Check that browser and server copies of the same events share an id.

Usage
    python match_events.py --browser browser.csv --server server.csv --backend 480

Both files need the columns event_name and event_id. Others are ignored.
--backend is the real number of the outcome for the same period and is used
with --outcome, Purchase by default. Standard library only.
"""
import argparse
import csv
import sys
from collections import Counter


def load(path):
    out = Counter()
    blank = Counter()
    with open(path, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            name, key = r["event_name"].strip(), (r["event_id"] or "").strip()
            if key.lower() in ("", "undefined", "null", "(not set)"):
                blank[name] += 1
            else:
                out[(name, key)] += 1
    return out, blank


def main():
    ap = argparse.ArgumentParser(description="Match browser and server events by id.")
    ap.add_argument("--browser", required=True)
    ap.add_argument("--server", required=True)
    ap.add_argument("--backend", type=float, default=0)
    ap.add_argument("--outcome", default="Purchase")
    a = ap.parse_args()
    try:
        (b, b_blank), (s, s_blank) = load(a.browser), load(a.server)
    except OSError as err:
        print(f"Cannot read a file: {err}")
        return 2
    except KeyError as err:
        print(f"Column {err} not found. Both files need event_name and event_id.")
        return 2
    names = sorted({n for n, _ in b} | {n for n, _ in s} | set(b_blank) | set(s_blank))
    print(f"{'Event':18} {'Both':>6} {'Browser only':>13} {'Server only':>12} {'No id':>6} {'Kept':>6} {'Overlap':>8}")
    notes, kept = [], {}
    for n in names:
        bi, si = {k for m, k in b if m == n}, {k for m, k in s if m == n}
        both, no_id = len(bi & si), b_blank[n] + s_blank[n]
        kept[n] = len(bi | si) + no_id
        overlap = both / len(bi | si) if bi | si else 0
        print(f"{n[:18]:18} {both:>6,} {len(bi - si):>13,} {len(si - bi):>12,} {no_id:>6,} {kept[n]:>6,} {overlap:>8.0%}")
        if no_id:
            notes.append(f"{n}. {no_id} copies have no id, so none of them can be merged.")
        if bi and si and not both:
            notes.append(f"{n}. No id is shared. The two sides make their own ids and every event counts twice.")
        repeats = sum(c - 1 for (m, _), c in list(b.items()) + list(s.items()) if m == n)
        if repeats:
            notes.append(f"{n}. {repeats} extra copies from the same side. Look for a second tag or a retry.")
        if si and len(si - bi) == 0 and len(bi - si) > 0:
            notes.append(f"{n}. The server adds nothing the browser did not have. It may copy the browser's gaps.")
    low = {}
    for n in names:
        low.setdefault(n.lower().replace("_", ""), []).append(n)
    for group in low.values():
        if len(group) > 1:
            notes.append(f"{', '.join(group)}. One event under several names. Copies merge only when the names match.")
    print()
    for x in notes or ["The ids line up."]:
        print("Note  " + x)
    if a.backend and a.outcome in kept:
        share = kept[a.outcome] / a.backend
        word = "Above the backend, so something counts twice" if share > 1 else "Not above the backend"
        print(f"\n{a.outcome} kept {kept[a.outcome]:,} against {a.backend:,.0f} in the backend, {share:.0%}. {word}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
