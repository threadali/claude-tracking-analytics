#!/usr/bin/env python3
"""Check a query on the GA4 export for costly or wrong habits before it runs.

Usage
    python lint_sql.py query.sql

It reads text. It does not connect to BigQuery and cannot tell whether the
query answers the question. Standard library only.
"""
import re
import sys

RULES = [
    ("ERROR", lambda q: "events_*" in q and "_table_suffix" not in q,
     "No _TABLE_SUFFIX filter on events_*. The whole history is read and billed."),
    ("ERROR", lambda q: re.search(r"select\s+\*(?!\s*(?:except|replace))", q),
     "SELECT * reads every column, and event_params and items are the heavy ones."),
    ("ERROR", lambda q: "'ga_session_id'" in q and "user_pseudo_id" not in q,
     "ga_session_id without user_pseudo_id. Different people share the same number."),
    ("ERROR", lambda q: re.search(r"key\s*=\s*'ga_session_id'", q)
     and re.search(r"value\.string_value\s+from\s+unnest\(event_params\)\s+where\s+key\s*=\s*'ga_session_id'", q),
     "ga_session_id is a whole number. string_value returns nothing."),
    ("ERROR", lambda q: re.search(r"sum\([^)]*purchase_revenue", q)
     and not re.search(r"row_number|distinct|qualify|group by\s+\S*transaction_id|any_value|max\([^)]*revenue", q),
     "Revenue is added with no removal of repeated transaction ids."),
    ("WARN", lambda q: re.search(r"(?<!session_)(?<!collected_)\btraffic_source\.(source|medium|name)", q),
     "traffic_source is the person's first source ever, not the session's or the sale's."),
    ("WARN", lambda q: re.search(r"(date|extract)\([^)]*timestamp_micros\(event_timestamp\)\s*\)", q),
     "Day taken from event_timestamp in UTC. event_date follows the property's time zone."),
    ("WARN", lambda q: re.search(r"(?:cross join|,)\s*unnest\((?:event_params|items)\)", q)
     and re.search(r"count\(\*\)|sum\(\s*(?:ecommerce\.)", q),
     "Joining UNNEST multiplies rows, and a count or order level sum then counts each event many times."),
    ("WARN", lambda q: re.search(r"\border by\b", q) and "limit" not in q and "group by" not in q,
     "ORDER BY on raw rows with no LIMIT is slow and can run out of memory."),
    ("WARN", lambda q: "events_*" in q and "_table_suffix" in q and "intraday" not in q
     and re.search(r"_table_suffix\s*>=", q) and not re.search(r"_table_suffix\s*<|between", q),
     "Open ended date range. It also matches the intraday tables, so today can be counted twice."),
    ("NOTE", lambda q: "'purchase'" in q and "transaction_id" not in q,
     "Purchases with no look at transaction_id. Count missing and repeated ids first."),
]


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip())
        return 2
    try:
        text = open(argv[1], encoding="utf-8-sig").read()
    except OSError as err:
        print(f"Cannot read {argv[1]}: {err}")
        return 2
    q = re.sub(r"--.*|#.*", "", text)
    q = re.sub(r"\s+", " ", re.sub(r"/\*.*?\*/", "", q, flags=re.S)).lower()
    found = [(level, msg) for level, test, msg in RULES if test(q)]
    dates = re.findall(r"between\s+'(\d{8})'\s+and\s+'(\d{8})'", q)
    for a, b in dates:
        print(f"Dates   {a} to {b}")
    for level, msg in found or [("OK", "No known bad habit found. Read the bytes estimate, then run one day.")]:
        print(f"{level:6}  {msg}")
    errors = sum(1 for f in found if f[0] == "ERROR")
    print(f"\nErrors {errors}, others {len(found) - errors}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
