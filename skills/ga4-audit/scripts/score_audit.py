#!/usr/bin/env python3
"""Score a GA4 audit from the result of each check.

Usage
    python score_audit.py results.csv
    python score_audit.py --results C1=fail C2=pass F1=fail ...

The CSV has the columns id and result. A result is pass, partial, fail, na or
unchecked. Ids and severities come from assets/checks.csv beside this script.
Checks left out are treated as unchecked. Standard library only.
"""
import argparse
import csv
import os
import sys

POINTS = [("Collection", 25), ("Configuration", 12), ("Events and key events", 18),
          ("Outcomes and revenue", 18), ("Traffic sources", 12), ("Data quality", 9),
          ("Links and governance", 6)]
WEIGHT = {"critical": 4, "high": 3, "medium": 2, "low": 1}
EARNED = {"pass": 1.0, "partial": 0.5, "fail": 0.0}
VALID = set(EARNED) | {"na", "unchecked"}


def main():
    parser = argparse.ArgumentParser(description="Score a GA4 audit.")
    parser.add_argument("file", nargs="?")
    parser.add_argument("--results", nargs="+", metavar="ID=RESULT")
    args = parser.parse_args()
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "..", "assets", "checks.csv"), encoding="utf-8") as fh:
        checks = {r["id"]: r for r in csv.DictReader(fh)}
    pairs = []
    if args.results:
        pairs = [tuple(p.partition("=")[::2]) for p in args.results]
    elif args.file:
        try:
            with open(args.file, encoding="utf-8-sig", newline="") as fh:
                pairs = [(r["id"], r["result"]) for r in csv.DictReader(fh)]
        except OSError as err:
            print(f"Cannot read {args.file}: {err}")
            return 2
        except KeyError as err:
            print(f"Column {err} not found. The file needs id and result.")
            return 2
    else:
        print("Give a CSV file or use --results.")
        return 2
    result = {}
    for cid, value in pairs:
        cid, value = cid.strip().upper(), (value or "").strip().lower()
        if cid not in checks or value not in VALID:
            print(f"Input problem. '{cid}={value}' needs a known check id and one of {', '.join(sorted(VALID))}.")
            return 2
        result[cid] = value

    print(f"{'Area':24} {'Score':>12} {'Checked':>9}  Failed or partial")
    earned = possible = applies = checked = 0
    for area, points in POINTS:
        got = full = n_apply = n_checked = 0
        bad = []
        for cid, c in checks.items():
            if c["area"] != area:
                continue
            value = result.get(cid, "unchecked")
            if value == "na":
                continue
            n_apply += 1
            if value == "unchecked":
                continue
            n_checked += 1
            w = WEIGHT[c["severity"]]
            full += w
            got += w * EARNED[value]
            if value != "pass":
                bad.append(cid)
        applies += n_apply
        checked += n_checked
        if full:
            score = points * got / full
            earned += score
            possible += points
            shown = f"{score:.1f} of {points}"
        else:
            shown = "not checked"
        print(f"{area:24} {shown:>12} {f'{n_checked} of {n_apply}':>9}  {', '.join(bad)}")
    if not possible:
        print("Nothing was checked, so there is no score.")
        return 1
    raw = 100 * earned / possible
    coverage = 100 * checked / applies
    critical = [c for c in checks if result.get(c) == "fail" and checks[c]["severity"] == "critical"]
    final = min(raw, 59) if critical else raw
    band = ("Reliable" if final >= 90 else "Usable with care" if final >= 75
            else "Directional only" if final >= 60 else "Not for money decisions")
    print()
    print(f"Raw score     {raw:.0f} of 100")
    if critical:
        print(f"Critical      {', '.join(critical)} failed, so the score is held at 59 or below")
    print(f"Final score   {final:.0f}, {band}")
    print(f"Coverage      {checked} of {applies} checks that apply, {coverage:.0f}%"
          + ("" if coverage >= 70 else ". Under 70%, so call the score provisional"))
    order = sorted((c for c in checks if result.get(c) in ("fail", "partial")),
                   key=lambda c: (-WEIGHT[checks[c]["severity"]], result[c] != "fail"))
    if order:
        print()
        print("Fix first")
        for c in order[:5]:
            print(f"  {c:4} {checks[c]['severity']:9} {result[c]:8} {checks[c]['check']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
