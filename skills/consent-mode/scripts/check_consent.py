#!/usr/bin/env python3
"""Check the consent code in saved page source. Order, signals and tags outside the banner.

Usage
    python check_consent.py page.html

Save the page with View Source in a fresh profile. The script reads the code
the server sent. A banner that loads its settings later must be tested in the
browser. It does not judge what the law asks for. Standard library only.
"""
import argparse
import re
import sys

SIGNALS = ["ad_storage", "analytics_storage", "ad_user_data", "ad_personalization"]
TAGS = {"Tag Manager": r"googletagmanager\.com/gtm\.js|GTM-[A-Z0-9]{4,}", "Google tag config": r"gtag\(\s*['\"]config['\"]",
        "Meta pixel": r"connect\.facebook\.net", "LinkedIn": r"snap\.licdn\.com", "TikTok": r"analytics\.tiktok\.com",
        "Microsoft Ads": r"bat\.bing\.com", "Hotjar": r"static\.hotjar\.com", "Clarity": r"clarity\.ms/tag"}
CALL = re.compile(r"gtag\(\s*['\"]consent['\"]\s*,\s*['\"](default|update)['\"]\s*,\s*\{(.*?)\}\s*\)", re.S)


def main():
    ap = argparse.ArgumentParser(description="Check the consent code in saved page source.")
    ap.add_argument("file")
    a = ap.parse_args()
    try:
        html = open(a.file, encoding="utf-8", errors="replace").read()
    except OSError as err:
        print(f"Cannot read {a.file}: {err}")
        return 2
    code = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    code = re.sub(r"<noscript.*?</noscript>", "", code, flags=re.S | re.I)
    out = []
    calls = [(m.start(), m[1], m[2]) for m in CALL.finditer(code)]
    defaults = [c for c in calls if c[1] == "default"]
    tags = sorted((m.start(), n) for n, p in TAGS.items() for m in [re.search(p, code)] if m)
    print("Order in the source")
    for pos, what in sorted([(c[0], "consent " + c[1]) for c in calls] + tags):
        print(f"  {what}")
    if not calls and not tags:
        print("  nothing found")
    if not defaults:
        out.append(("ERROR", "No consent default in the source. If a banner tool sets it, prove it in the browser."))
    for pos, kind, body in calls:
        found = dict(re.findall(r"['\"]?(\w+)['\"]?\s*:\s*['\"](granted|denied)['\"]", body))
        region = re.search(r"region['\"]?\s*:\s*\[(.*?)\]", body, re.S)
        where = " for regions " + re.sub(r"['\"\s]", "", region[1]) if region else ""
        missing = [s for s in SIGNALS if s not in found]
        if kind == "default":
            if missing:
                out.append(("ERROR", f"Default{where} leaves out {', '.join(missing)}."))
            granted = [s for s in SIGNALS if found.get(s) == "granted"]
            if granted:
                out.append(("WARN", f"Default{where or ' for everyone'} grants {', '.join(granted)}. Confirm this is the owner's decision."))
            if "wait_for_update" not in body and not granted:
                out.append(("NOTE", f"Default{where} has no wait_for_update. A slow banner can miss the first page view."))
    if defaults:
        first = min(c[0] for c in defaults)
        for pos, name in tags:
            if pos < first:
                out.append(("ERROR", f"{name} comes before the consent default."))
    for pos, name in tags:
        if name in ("Tag Manager", "Google tag config"):
            continue
        near = code[max(0, code.rfind("<script", 0, pos)):pos]
        if not re.search(r"type=['\"]text/plain['\"]|data-(?:cookie)?consent|data-category", near):
            out.append(("ERROR", f"{name} sits in the page with no consent marker. It runs before any choice."))
    print()
    for level, text in out or [("OK", "Nothing wrong in the source. Now run the browser tests.")]:
        print(f"{level:6} {text}")
    n = sum(1 for x in out if x[0] == "ERROR")
    print(f"\nErrors {n}, others {len(out) - n}")
    return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main())
