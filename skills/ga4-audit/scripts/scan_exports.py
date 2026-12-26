#!/usr/bin/env python3
"""Scan GA4 exports for faults that can be counted. It points at suspects, a person judges them.

Usage
    python scan_exports.py --events events.csv --pages pages.csv --sources sources.csv --own-domain example.com

Each file is optional. The first column is the name (event, page path, or
"source / medium") and the second is the count. Header names do not matter and
comment lines that start with # are skipped, so a GA4 download works as it is.
Standard library only.
"""
import argparse
import csv
import re
import sys
from collections import defaultdict
from urllib.parse import unquote

EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[a-z]{2,}", re.I)
PHONE = re.compile(r"(?:phone|tel|mobile)=\+?[\d ()-]{7,}", re.I)
SECRET = re.compile(r"[?&](?:token|password|session|auth|key|email|name)=", re.I)
PAYMENT = ("paypal", "stripe", "klarna", "adyen", "checkout.", "afterpay", "mollie", "razorpay")


def load(path):
    rows = []
    with open(path, encoding="utf-8-sig", newline="") as fh:
        for r in csv.reader(line for line in fh if not line.startswith("#")):
            if len(r) < 2:
                continue
            try:
                rows.append((r[0].strip(), float(r[1].replace(",", ""))))
            except ValueError:
                continue
    return rows


def split_names(rows):
    groups = defaultdict(list)
    for name, n in rows:
        groups[re.sub(r"[\s_-]+", "", name.lower())].append((name, n))
    return [g for g in groups.values() if len({name for name, _ in g}) > 1]


def main():
    p = argparse.ArgumentParser(description="Scan GA4 exports for countable faults.")
    p.add_argument("--events")
    p.add_argument("--pages")
    p.add_argument("--sources")
    p.add_argument("--own-domain", action="append", default=[])
    a = p.parse_args()
    if not (a.events or a.pages or a.sources):
        print("Give at least one of --events, --pages or --sources.")
        return 2
    found = []
    try:
        if a.events:
            rows = load(a.events)
            counts = dict(rows)
            for g in split_names(rows):
                found.append(("E2", "Same event, several spellings. " + ", ".join(f"{n} {c:,.0f}" for n, c in g)))
            for n, _ in rows:
                if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", n):
                    found.append(("E2", f"Event name '{n}' breaks the naming rules"))
            views, starts = counts.get("page_view", 0), counts.get("session_start", 0)
            if starts:
                found.append(("C1", f"Page views for each session {views / starts:.2f}. Compare with one hand counted visit"))
            for n in ("purchase", "generate_lead"):
                if starts and counts.get(n, 0) > starts * 0.3:
                    found.append(("E4", f"{n} is {100 * counts[n] / starts:.0f}% of sessions, too high to be real for most sites"))
        if a.pages:
            rows = load(a.pages)
            for n, c in rows:
                text = unquote(n)
                if EMAIL.search(text) or PHONE.search(text):
                    found.append(("Q1", f"Personal data shape in a page address, {c:,.0f} views. Row not printed here"))
                elif SECRET.search(text):
                    found.append(("Q1", f"Sensitive looking parameter in {text.split('?')[0]}, {c:,.0f} views"))
            clean = defaultdict(set)
            for n, _ in rows:
                clean[n.split("?")[0].lower().rstrip("/") or "/"].add(n)
            split = [k for k, v in clean.items() if len(v) > 1]
            if split:
                found.append(("Q7", f"{len(split)} pages are split over several rows, such as {split[0]}"))
            total = sum(c for _, c in rows)
            for label, code in (("(other)", "Q4"), ("(not set)", "Q5")):
                share = sum(c for n, c in rows if n == label)
                if share:
                    found.append((code, f"{label} holds {100 * share / total:.1f}% of the rows' total"))
        if a.sources:
            rows = load(a.sources)
            total = sum(c for _, c in rows)
            for g in split_names(rows):
                found.append(("S3", "Same source, several spellings. " + ", ".join(f"{n} {c:,.0f}" for n, c in g)))
            for n, c in rows:
                low = n.lower()
                if any(d.lower() in low for d in a.own_domain):
                    found.append(("S4", f"Own domain as a source, {n}, {100 * c / total:.1f}%"))
                if any(d in low for d in PAYMENT):
                    found.append(("F7", f"Payment provider as a source, {n}, {100 * c / total:.1f}%"))
                if "(not set)" in low:
                    found.append(("S1", f"{n} holds {100 * c / total:.1f}%"))
    except OSError as err:
        print(f"Cannot read the file: {err}")
        return 2
    print("Check  Suspect")
    for code, text in sorted(found):
        print(f"{code:5}  {text}")
    print()
    print(f"Suspects  {len(found)}. Open each one in the property before it becomes a finding.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
