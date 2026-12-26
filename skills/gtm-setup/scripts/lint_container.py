#!/usr/bin/env python3
"""Check an exported Google Tag Manager container for faults that can be counted.

Usage
    python lint_container.py GTM-XXXXXXX.json

Export the file in Tag Manager under Admin, Export Container. The script reads
it, changes nothing and sends nothing. It points at suspects. A person decides.
Standard library only.
"""
import argparse
import json
import re
import sys
from collections import defaultdict

BUILT_IN = {"2147479553": "All Pages", "2147479572": "Consent Initialization", "2147479573": "Initialization"}
CLICKS = {"CLICK", "LINK_CLICK"}
NAME = re.compile(r"^[A-Za-z0-9 ]+ - .+")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[a-z]{2,}", re.I)


def param(item, key):
    for p in item.get("parameter", []):
        if p.get("key") == key:
            return p.get("value", "")
    return ""


def main():
    ap = argparse.ArgumentParser(description="Check an exported Tag Manager container.")
    ap.add_argument("file")
    a = ap.parse_args()
    try:
        with open(a.file, encoding="utf-8-sig") as fh:
            v = json.load(fh)["containerVersion"]
    except (OSError, ValueError, KeyError) as err:
        print(f"Cannot read a container export from {a.file}: {err}")
        return 2
    tags, triggers, variables = v.get("tag", []), v.get("trigger", []), v.get("variable", [])
    trig = {t["triggerId"]: t for t in triggers}
    out = []

    def add(level, where, text):
        out.append((level, where, text))

    google, events = defaultdict(list), defaultdict(list)
    used = set()
    for t in tags:
        name = t["name"]
        fire = t.get("firingTriggerId", [])
        used.update(fire + t.get("blockingTriggerId", []))
        kinds = {trig[i]["type"] for i in fire if i in trig}
        if t.get("paused"):
            add("NOTE", name, "Paused. Keep it only with a reason in its notes.")
            continue
        if not fire:
            add("WARN", name, "Has no trigger. Fine only for a setup or cleanup tag.")
        if t["type"] == "googtag":
            google[param(t, "tagId")].append(name)
        if t["type"] == "gaawe":
            event = param(t, "eventName")
            for i in fire:
                events[(event, i)].append(name)
            if event == "page_view" and "HISTORY_CHANGE" in kinds:
                add("WARN", name, "Page view on a history change. Turn off the same setting in enhanced measurement or views double.")
            if event in ("purchase", "generate_lead", "sign_up") and kinds & CLICKS:
                add("ERROR", name, f"{event} fires on a click. It counts attempts, not successes.")
        page = {"PAGEVIEW", "DOM_READY", "WINDOW_LOADED"} & kinds or "2147479553" in fire
        if page and "HISTORY_CHANGE" in kinds:
            add("ERROR", name, "Fires on page load and on history change. Expect doubles on some pages.")
        if t["type"] == "html":
            code = param(t, "html")
            add("WARN", name, "Custom HTML. Confirm who wrote it and what it loads.")
            if "document.write" in code:
                add("ERROR", name, "Uses document.write, which can blank or block the page.")
            if EMAIL.search(code):
                add("WARN", name, "Holds something shaped like an email address.")
        status = (t.get("consentSettings") or {}).get("consentStatus", "NOT_SET")
        if status in ("NOT_SET", "notSet") and t["type"] not in ("googtag", "gaawe", "awct", "sp", "gclidw"):
            add("WARN", name, "No consent setting. Tags of other vendors do not read Google's signals by themselves.")
        if not NAME.match(name):
            add("NOTE", name, "Name does not follow Platform - Type - Detail.")
    for tid, names in google.items():
        if len(names) > 1:
            add("ERROR", tid, "Loaded by several Google tags, " + ", ".join(names) + ".")
    for (event, i), names in events.items():
        if len(names) > 1:
            where = trig[i]["name"] if i in trig else BUILT_IN.get(i, i)
            add("ERROR", event, f"Sent by {len(names)} tags on the trigger {where}, " + ", ".join(names) + ".")
    group = {str(p.get("value")) for t in triggers for q in t.get("parameter", []) for p in q.get("list", [])}
    for t in triggers:
        if t["triggerId"] not in used | group:
            add("NOTE", t["name"], "Trigger used by no tag.")
    text = json.dumps([tags, triggers, variables])
    for x in variables:
        if "{{" + x["name"] + "}}" not in text:
            add("NOTE", x["name"], "Variable used nowhere.")
        if x["type"] == "d" or (x["type"] == "jsm" and "querySelector" in param(x, "javascript")):
            add("WARN", x["name"], "Reads the visible page. It breaks when the design changes. Ask for a data layer value.")
    rank = {"ERROR": 0, "WARN": 1, "NOTE": 2}
    out.sort(key=lambda r: (rank[r[0]], r[1]))
    pub = v.get("container", {}).get("publicId", "")
    print(f"Container {pub}, {len(tags)} tags, {len(triggers)} triggers, {len(variables)} variables")
    print()
    print(f"{'Level':6} {'Item':32} Finding")
    for level, where, msg in out:
        print(f"{level:6} {where[:32]:32} {msg}")
    n = [sum(1 for r in out if r[0] == k) for k in rank]
    print()
    print(f"Errors {n[0]}, warnings {n[1]}, notes {n[2]}")
    return 1 if n[0] else 0


if __name__ == "__main__":
    sys.exit(main())
