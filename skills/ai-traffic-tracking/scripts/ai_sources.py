#!/usr/bin/env python3
"""Sort session sources into AI assistants, lookalikes and the rest, and compare rates.

Usage
    python ai_sources.py sources.csv
    python ai_sources.py sources.csv --regex

The CSV needs the columns source, sessions and key_events. An optional column
engaged adds the engagement rate. Rates carry a 95 percent range (Wilson), so a
small sample shows how little it proves. --regex prints the channel rule.
The list of assistants is a starting list. Standard library only.
"""
import argparse
import csv
import math
import re
import sys

ASSISTANTS = [("ChatGPT", r"chatgpt|openai"), ("Perplexity", r"perplexity"), ("Gemini", r"gemini\.google"),
              ("Copilot", r"copilot\.microsoft"), ("Claude", r"claude\.ai"), ("DeepSeek", r"deepseek"),
              ("Meta AI", r"meta\.ai"), ("Grok", r"grok\.com"), ("Mistral", r"mistral\.ai"),
              ("Phind", r"phind"), ("You.com", r"(?:^|\.)you\.com"), ("Poe", r"(?:^|\.)poe\.com")]
HINT = re.compile(r"(?:^|[.\-_ ])ai(?:$|[.\-_ ])|gpt|copilot|chatbot|llm|assistant", re.I)
SEARCH = re.compile(r"^(google|bing|duckduckgo|yahoo|ecosia|brave|yandex|baidu)$", re.I)


def wilson(k, n):
    if not n:
        return 0.0, 0.0
    z, p = 1.96, k / n
    mid, half = p + z * z / (2 * n), z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (mid - half) / (1 + z * z / n), (mid + half) / (1 + z * z / n)


def main():
    ap = argparse.ArgumentParser(description="Sort sources into AI assistants and the rest.")
    ap.add_argument("file", nargs="?")
    ap.add_argument("--regex", action="store_true")
    a = ap.parse_args()
    if a.regex:
        print(".*(" + "|".join(p for _, p in ASSISTANTS).replace("(?:^|\\.)", "") + ").*")
    if not a.file:
        return 0 if a.regex else 2
    groups, look, search, total = {}, [], [0, 0], 0
    try:
        with open(a.file, encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                src = r["source"].strip()
                n, k = (int(float(r[c].replace(",", "") or 0)) for c in ("sessions", "key_events"))
                total += n
                name = next((x for x, p in ASSISTANTS if re.search(p, src, re.I)), None)
                if name:
                    g = groups.setdefault(name, [0, 0])
                    g[0] += n
                    g[1] += k
                elif SEARCH.match(src):
                    search[0] += n
                    search[1] += k
                elif HINT.search(src):
                    look.append((src, n))
    except (OSError, KeyError, ValueError) as err:
        print(f"Input problem. {err}")
        return 2
    if not total:
        print("No sessions found.")
        return 1
    print(f"{'Source':16} {'Sessions':>9} {'Key events':>11} {'Rate':>7}  Likely range")

    def row(name, n, k):
        lo, hi = wilson(min(k, n), n)
        print(f"{name:16} {n:>9,} {k:>11,} {k / n if n else 0:>7.1%}  {lo:.1%} to {hi:.1%}")
        return lo, hi

    for name, (n, k) in sorted(groups.items(), key=lambda x: -x[1][0]):
        row(name, n, k)
    ai = [sum(g[i] for g in groups.values()) for i in (0, 1)]
    print()
    lo, hi = row("All assistants", *ai)
    if search[0]:
        slo, shi = row("Search engines", *search)
        apart = lo > shi or hi < slo
        print("\nReading   " + ("The two ranges do not overlap, so the gap is probably real."
                                if apart else "The ranges overlap. Do not claim that one converts better."))
    print(f"Share     {ai[0] / total:.2%} of all sessions in the file")
    for src, n in look:
        print(f"Check     {src}, {n:,} sessions, looks like an assistant and is not on the list")
    return 0


if __name__ == "__main__":
    sys.exit(main())
