#!/usr/bin/env python3
"""Read GA4 requests saved from the browser and say what was really sent.

Usage
    python read_hits.py network.har
    python read_hits.py requests.txt
    python read_hits.py --url "https://www.google-analytics.com/g/collect?v=2&tid=G-ABC123&en=page_view"

A HAR file is the network tab's own export. A text file holds one request
address on each line, and may start with a time in seconds and a space.
A HAR can hold cookies and personal data, so keep it out of tickets and
delete it afterwards. Personal data found in a hit is flagged, never printed.
Standard library only.
"""
import argparse
import json
import re
import sys
from datetime import datetime
from urllib.parse import parse_qsl, urlsplit

EMAIL = re.compile(r"[\w.+-]+(?:@|%40)[\w-]+\.[a-z]{2,}", re.I)
NEAR = 3.0


def is_hit(url):
    parts = urlsplit(url)
    return parts.path.endswith("/collect") and "tid=G-" in url


def expand(when, url, body, status):
    base = dict(parse_qsl(urlsplit(url).query, keep_blank_values=True))
    lines = [x for x in (body or "").splitlines() if x.strip()] or [""]
    for line in lines:
        yield when, {**base, **dict(parse_qsl(line, keep_blank_values=True))}, status


def from_har(text):
    first = None
    for e in json.loads(text)["log"]["entries"]:
        url = e["request"]["url"]
        if not is_hit(url):
            continue
        t = datetime.fromisoformat(e["startedDateTime"].replace("Z", "+00:00")).timestamp()
        first = t if first is None else first
        body = (e["request"].get("postData") or {}).get("text", "")
        yield from expand(t - first, url, body, e.get("response", {}).get("status"))


def from_text(text):
    for i, line in enumerate(x.strip() for x in text.splitlines()):
        m = re.match(r"(?:([\d.]+)\s+)?(https?://\S+)", line)
        if m and is_hit(m[2]):
            yield from expand(float(m[1]) if m[1] else None, m[2], "", None)


def consent(gcs):
    m = re.fullmatch(r"G1([01-])([01-])", gcs or "")
    if not m:
        return "not sent"
    word = {"1": "yes", "0": "no", "-": "unset"}
    return f"ads {word[m[1]]}, analytics {word[m[2]]}"


def main():
    p = argparse.ArgumentParser(description="Read GA4 requests saved from the browser.")
    p.add_argument("file", nargs="?")
    p.add_argument("--url", nargs="+")
    a = p.parse_args()
    try:
        if a.url:
            hits = list(from_text("\n".join(a.url)))
        elif a.file:
            text = open(a.file, encoding="utf-8-sig").read()
            hits = list(from_har(text) if text.lstrip().startswith("{") else from_text(text))
        else:
            print("Give a HAR file, a text file of requests or --url.")
            return 2
    except (OSError, ValueError, KeyError) as err:
        print(f"Cannot read the input: {err}")
        return 2
    if not hits:
        print("No GA4 requests found. Check that the network filter was empty when the file was saved.")
        return 1
    print(f"{'#':>2} {'Time':>6}  {'Property':14} {'Event':18} {'Consent':25} Page")
    notes, seen = [], []
    for i, (when, h, status) in enumerate(hits, 1):
        name, tid = h.get("en", "(none)"), h.get("tid", "")
        page = urlsplit(h.get("dl", "")).path or "(none)"
        shown = "" if when is None else f"{when:.1f}s"
        print(f"{i:>2} {shown:>6}  {tid[:14]:14} {name[:18]:18} {consent(h.get('gcs')):25} {page[:40]}")
        if status and not 200 <= status < 300:
            notes.append(f"Hit {i} got status {status}. It may not have been accepted.")
        if any(EMAIL.search(str(v)) for v in h.values()):
            notes.append(f"Hit {i} carries something shaped like an email address. Stop it at the source.")
        for key, value in h.items():
            if key.startswith("ep") and value.strip().lower() in ("", "undefined", "null", "nan", "[object object]"):
                notes.append(f"Hit {i}, {name}, parameter {key.split('.', 1)[-1]} is empty or '{value}'.")
        if name == "purchase":
            for need, label in (("ep.transaction_id", "transaction id"), ("cu", "currency"), ("epn.value", "value")):
                if not h.get(need):
                    notes.append(f"Hit {i}, purchase has no {label} as expected in {need}.")
        for j, (w2, h2) in enumerate(seen, 1):
            same = all(h.get(k) == h2.get(k) for k in ("tid", "en", "dl", "ep.transaction_id"))
            if same and (when is None or w2 is None or when - w2 <= NEAR):
                gap = "" if when is None or w2 is None else f", {when - w2:.1f}s apart"
                notes.append(f"Hits {j} and {i} are the same {name} on the same page{gap}. Likely counted twice.")
        seen.append((when, h))
    for key, label in (("cid", "browser ids"), ("sid", "session ids")):
        for tid in sorted({h.get("tid", "") for _, h in seen}):
            ids = {h[key] for _, h in seen if h.get("tid") == tid and h.get(key)}
            if len(ids) > 1:
                notes.append(f"{len(ids)} {label} for {tid} in one visit. The session broke between pages or domains.")
    tids = sorted({h.get("tid", "") for _, h in seen})
    if len(tids) > 1:
        notes.append(f"{len(tids)} properties receive hits, {', '.join(tids)}. Confirm that each is meant to.")
    print()
    for n in notes or ["Nothing suspicious in these hits."]:
        print("Note  " + n)
    print()
    print(f"Hits {len(hits)}, notes {len(notes)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
