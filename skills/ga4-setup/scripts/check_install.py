#!/usr/bin/env python3
"""Count the analytics tags in saved page source and point at doubled or misplaced installs.

Usage
    python check_install.py home.html product.html checkout.html

Save each page with View Source, not with Save As, so the code is what the
server sent. Tags added later by the container or an app do not show here, so
confirm with the network tab. Standard library only, no network calls.
"""
import argparse
import re
import sys

CONTAINER = re.compile(r"GTM-[A-Z0-9]{4,10}")
LOADER = re.compile(r"gtag/js\?id=((?:G|AW|GT)-[A-Z0-9]+)")
CONFIG = re.compile(r"gtag\(\s*['\"]config['\"]\s*,\s*['\"](G-[A-Z0-9]+)")
OLD = re.compile(r"\bUA-\d{4,}-\d+\b|google-analytics\.com/(?:analytics|ga)\.js")
OTHERS = {"Meta pixel": "connect.facebook.net", "LinkedIn": "snap.licdn.com", "TikTok": "analytics.tiktok.com",
          "Microsoft Ads": "bat.bing.com", "Clarity": "clarity.ms", "Hotjar": "static.hotjar.com"}


def main():
    ap = argparse.ArgumentParser(description="Count analytics tags in saved page source.")
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()
    sets, faults = {}, []
    for path in a.files:
        try:
            html = open(path, encoding="utf-8", errors="replace").read()
        except OSError as err:
            print(f"Cannot read {path}: {err}")
            return 2
        name = re.split(r"[\\/]", path)[-1]
        live = re.sub(r"<!--.*?-->", "", html, flags=re.S)
        scripts = re.sub(r"<noscript.*?</noscript>", "", live, flags=re.S | re.I)
        gtm = CONTAINER.findall(scripts)
        config = CONFIG.findall(scripts)
        ids = sorted(set(gtm) | set(config) | set(LOADER.findall(scripts)))
        sets[name] = tuple(ids)
        others = [k for k, v in OTHERS.items() if v in scripts]
        print(f"{name}\n  Ids      {', '.join(ids) or 'none'}\n  Others   {', '.join(others) or 'none in source'}")
        if not ids:
            faults.append((name, "No Google tag in source. Confirm in the network tab before calling it missing."))
        if len(set(gtm)) > 1:
            faults.append((name, f"{len(set(gtm))} containers. Find who owns the second."))
        for g in sorted(set(gtm)):
            if gtm.count(g) > 1:
                faults.append((name, f"{g} appears {gtm.count(g)} times. The snippet may be pasted twice."))
        if gtm and config:
            faults.append((name, f"A container and a hard coded tag for {', '.join(sorted(set(config)))}. Page views may double."))
        for c in sorted(set(config)):
            if config.count(c) > 1:
                faults.append((name, f"{c} is configured {config.count(c)} times."))
        if OLD.search(scripts):
            faults.append((name, "Leftover code from the old Universal Analytics."))
        first = min((m.start() for m in (CONTAINER.search(scripts), CONFIG.search(scripts)) if m), default=None)
        default = re.search(r"['\"]consent['\"]\s*,\s*['\"]default['\"]", scripts)
        if default and first is not None and default.start() > first:
            faults.append((name, "The consent default comes after the tag. It must come first."))
        head = scripts.lower().find("</head>")
        if first is not None and 0 <= head < first:
            faults.append((name, "The tag loads after the head. Early exits are missed."))
    if len(set(sets.values())) > 1:
        faults.append(("All pages", "The pages do not carry the same ids. Compare the lists above."))
    print()
    for where, text in faults or [("All pages", "Nothing wrong in the source given.")]:
        print(f"{where}: {text}")
    print(f"\nPages {len(a.files)}, findings {len(faults)}")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
