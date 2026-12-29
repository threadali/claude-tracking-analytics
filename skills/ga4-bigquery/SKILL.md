---
name: ga4-bigquery
description: Write and check SQL for the GA4 BigQuery export, covering the event table shape, unnesting event parameters, building sessions, traffic sources, purchases without repeats, landing pages and funnels, keeping query cost down and explaining why the result differs from the GA4 interface, with a reference file of ready queries. Use when asked for GA4 BigQuery SQL, how to query the GA4 export, unnest event_params, count sessions or users in BigQuery, get source and medium or revenue from the export, build a funnel in SQL, cut BigQuery cost, or why BigQuery numbers do not match GA4.
metadata:
  version: 1.1.0
---

# GA4 BigQuery

The export gives you every event as a raw row, with no sampling and no row limits. It also gives you none of the interface's convenience. Sessions, sources and revenue have to be built by hand, and a careless query scans the whole history and bills for it. This skill writes the query, keeps it cheap and checks it against the interface.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **Reading is free to propose, running can cost.** Show the query and the bytes it will scan before running it on more than one day.
- **Ask first**
  - Any statement that writes. `CREATE`, `INSERT`, `DELETE`, `MERGE`, scheduled queries.
  - A run above the scan limit the owner set. With no limit set, ask for one.
  - Exporting rows that hold a person's id.
- **Never**
  - Touch the raw `events_` tables with anything but `SELECT`. Lost raw data cannot be exported again.
  - Say a query works when it was only written.
  - Join analytics ids to customer names without the privacy owner's yes.
  - State current prices or quotas from memory. Read them in the cloud console.
- **Where facts come from.** The table's own schema tab, Google's export schema page, the tracking plan for names, then the interface for a sanity check. If the schema tab and a sample query disagree on a field, the schema tab is right for this table.

## 0. Start
1. The question in plain words and the dates.
2. The project, the dataset name and whether tables are daily, streaming or both.
3. The events and parameters involved, from the tracking plan.
4. The figure in the GA4 interface for the same question, to check against.

| Request | Do |
|---|---|
| A number for a report | Ready query, one day test, range, check against the interface |
| "My query is wrong" | Lint it, then the wrong number table, then one day by hand |
| "It costs too much" | Bytes for each column, dates, then a summary table |
| A dashboard feed | Summary table with the owner's yes, never raw events |
| A question the interface answers well | Say so. SQL is not needed for sessions by channel last month |
| History before the link date | Not in the export. Say so and use the interface |

## The shape of the export
| Thing | How it is stored |
|---|---|
| Tables | One for each day, named `events_YYYYMMDD`, in a dataset named `analytics_` plus the property number. Today's rows sit in `events_intraday_` tables when streaming is on |
| A row | One event |
| Parameters | A repeated list in `event_params`. Each has a `key` and a `value` with `string_value`, `int_value`, `float_value` and `double_value`. Only one is filled |
| A person | `user_pseudo_id`, the browser's id. `user_id` only if the site sends one |
| A session | `user_pseudo_id` together with the `ga_session_id` parameter. The session id alone is not unique |
| Time | `event_timestamp` is microseconds in UTC. `event_date` is the day in the property's time zone |
| Source of the session | `session_traffic_source_last_click` in newer exports. Check that the oldest table in your range has it. `traffic_source` is the person's first ever source, not the session's |
| Orders | `ecommerce.transaction_id` and `ecommerce.purchase_revenue` on `purchase` events, with products in `items` |

**Things that differ between properties**
- Streaming tables only, daily only, or both. Both can hold today twice.
- The daily export of a standard property is limited to 1 million events a day. A property that keeps going over it has the export paused, and the missed days are not filled in later. Streaming has no such limit. Run the missing days query.
- Streaming tables are best effort and leave out some source fields for new visitors. Use the daily table for source questions.
- Older tables lack newer fields. Read the schema tab of the oldest table in the range.
- Region is fixed for the dataset. Tables in two regions cannot be joined.

## The method
1. **Write the question as a sentence** with its unit, scope and dates. "Orders, counted once for each id, by session channel, 1 to 28 November."
2. **Check the range.** Missing and thin days query.
3. **Pick the start.** `references/queries.md` for everyday questions, `references/more-queries.md` for health checks, products, paths, return visits and the summary table.
4. **Reduce to the right grain first.** One row for each session, order or person in the first step. Count in the second. Most wrong numbers come from counting events and calling them something else.
5. **Limit the dates** with `_TABLE_SUFFIX`, both ends.
6. **Name the columns.** Never `SELECT *`.
7. **Lint it** with the script.
8. **Read the bytes** in the editor before running.
9. **Run one day.** Pick ten rows and follow one person by hand through the events.
10. **Check against the interface** for the same day, then the range.
11. **Explain the gap** with the table below, or keep looking.
12. **Save** with a comment that states question, unit, author, date and the check made.

## The pattern every query uses
```sql
SELECT
  PARSE_DATE('%Y%m%d', event_date) AS day,
  COUNT(DISTINCT user_pseudo_id) AS users,
  COUNT(DISTINCT CONCAT(user_pseudo_id, '-', CAST((
    SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'ga_session_id'
  ) AS STRING))) AS sessions,
  COUNTIF(event_name = 'page_view') AS page_views
FROM `your-project.analytics_123456789.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20261101' AND '20261128'
GROUP BY day
ORDER BY day;
```

Three things to notice. The date filter is on `_TABLE_SUFFIX`, so only 28 tables are read. A parameter is pulled out with a small `SELECT` over `UNNEST(event_params)`. A session is the person's id joined to the session id.

## The linter
```
$ python scripts/lint_sql.py assets/sample-bad.sql
ERROR   No _TABLE_SUFFIX filter on events_*. The whole history is read and billed.
ERROR   Revenue is added with no removal of repeated transaction ids.
WARN    traffic_source is the person's first source ever, not the session's or the sale's.
WARN    Day taken from event_timestamp in UTC. event_date follows the property's time zone.
NOTE    Purchases with no look at transaction_id. Count missing and repeated ids first.

Errors 2, others 3
```

How to read this run. The query looks sensible and has five faults. It would scan every day ever exported, add repeated orders twice, credit each person's first visit and cut days at the wrong hour. Use `python3` where `python` is not found. The linter reads text. A clean result means no known bad habit, not a right answer.

## What is in the reference file
| Query | Answers |
|---|---|
| Daily totals | Users, sessions and page views by day |
| Sessions by source and medium | Where sessions and leads came from |
| Orders and revenue | Orders by day with repeats removed |
| Repeated transactions | Which order ids were sent more than once |
| Landing pages | The first page of each session |
| Closed funnel | People who passed each store step in order |
| AI assistant sessions | Sessions from AI assistants by source |
| Parameter inventory | Every parameter each event sends and its type |

`references/more-queries.md` adds these.

| Query | Answers |
|---|---|
| Missing or thin days | Whether the range is whole |
| Purchase health | How many purchases have no id or no revenue |
| Events without a person or session | What consent removed from session counts |
| Products sold | Orders, units and revenue by product, repeats removed |
| Channel paths | Input for the attribution script |
| Do people come back | Return by week of first visit |
| Days to purchase | The window your buyers need |
| Daily summary table | A small table for dashboards |

## Wrong numbers and their cause
| What you see | Cause | Fix |
|---|---|---|
| Sessions far too low | Counted `ga_session_id` alone | Join it to the person id |
| Totals many times too high | `UNNEST` in the FROM clause, then a count of rows | Pull the value with a small `SELECT`, or count distinct |
| A parameter is always null | Wrong value field | Run the parameter inventory |
| Revenue above the store | Repeats | One row for each id first |
| Every buyer from Direct or one old campaign | `traffic_source` used for sales | Session source fields |
| Days shifted | UTC timestamp | `event_date` |
| A session under two sources | Source taken from any event | One source for each session, by rule |
| Funnel wider at the bottom | Steps counted with no order or person | Closed funnel query |
| Today doubled | Daily and intraday both matched | Close the suffix range |
| Rate looks odd by group | Average of rates | Add the counts, then divide |

## Why the result differs from the interface
| Cause | Effect |
|---|---|
| The interface estimates large user counts | User totals differ by a small share |
| Modelled data for visitors who declined cookies | In the interface, never in the export |
| Reporting identity | The interface can join devices by user id and add modelled users. Set it to device based while you compare |
| Attribution | The interface applies its model. The export holds raw source fields |
| Time zone | `event_date` follows the property. A filter on `event_timestamp` follows UTC |
| Late events | A daily table is updated for up to two days after its own date, now and then later |
| Rows withheld on small numbers | Hidden in the interface, present in the export |

A gap of a few percent on sessions and users is normal. Orders and revenue should match closely once repeats are removed.

**How close is close enough.** Working lines. Sessions within about 5 percent. Users wider on large sites. Key events within 2 to 3 percent after consent is considered. Orders by id should match a list taken from the interface. Outside that, look for a cause before sharing.

## Keeping the cost down
- Filter `_TABLE_SUFFIX` with fixed dates, not with a calculation the engine cannot plan around.
- Name the columns. `event_params` and `items` are the heavy ones, so leave them out when they are not needed.
- Build a small daily summary table once and point dashboards at that, never at the raw events.
- Set a maximum bytes billed on the query and a budget alert on the project.
- Test on one day. Then one week. Then the range.

**Bigger choices**

| Situation | Choose |
|---|---|
| One question, once | Raw query, one range |
| The same question weekly | Saved query with date variables |
| A dashboard, or more than a few people | Summary table, rebuilt daily for the last four days |
| Many different questions on the same sessions | A session table with one row for each session |
| History kept past the property's needs | Ask the owner how long person level rows should be kept |

## Places a careless query misses
- Purchases with an empty id, which `NOT IN` drops without a word.
- Null ids turning a whole `CONCAT` key into null, so rows vanish.
- Text and number versions of one parameter after a tag change. Read both with `COALESCE`.
- Letter case in event names.
- Test and staging hosts in the same property. Filter the hostname.
- Midnight sessions counted on two days.
- The last three days still filling in.
- Time zone or tag changes inside the range.
- `APPROX` functions used for a figure that must match exactly.
- Joining two large tables before filtering either.

## Tick before sharing
Work through `references/checks.md`. It holds 45 checks with fault and fix on the question, data, grain, fields, orders, cost and result, and which to run first for each kind of request.

## Judge the query before it feeds a decision
An unrun query is labelled "written, not run" and feeds no decision. A run one feeds a decision when the first four lines hold. Settle cost and care before it is saved or scheduled.

| Part | Holds when |
|---|---|
| Question | Unit, scope and dates stated, grain is right |
| Correct habits | Linter clean, reasons given for any warning |
| Tested | One day run, one person followed by hand |
| Checked | Compared with the interface or the store, gap explained |
| Cost and care | Bytes known, columns named, no writes without a yes |

## Illustration, counting listeners or listening
Picture a made up audio site with a `play_started` event.
- "How many plays" counts events.
- "How many people played" counts person ids.
- "How many visits had a play" counts session keys.
- Three right answers, often several times apart. The sentence in step 1 is what stops the wrong one reaching a slide.

## Confirm with the owner, only when it changes the work
- **Scan limit for each query.** Recommend setting a maximum on the project before starting.
- **May a summary dataset be created.** Recommend yes, apart from the raw one.
- **Which interface figure should it match.** Recommend the one in the current report.

## Rules that matter
- Count sessions with both ids. Counting `ga_session_id` alone merges different people.
- Read each parameter from the value field its type uses. A number stored as `int_value` is null in `string_value`.
- Remove repeats before adding revenue.
- Use `event_date` for days so they match the interface.
- Do not use `traffic_source` for session or campaign questions.
- Say the unit in every column name. `sessions`, `users`, `orders`.

## Output format
The query is code, the result and the check are tables, the rest is short bullets.
1. **Question** in one sentence.
2. **Status.** Run on which dates, or written and not run.
3. **Query** with comments on lines that carry a rule.
4. **Linter result** and bytes.
5. **Result**, small, units in the column names.
6. **Check.** This result, the interface, the gap, the reason.
7. **Limits of the answer.** Consent, repeats left out, missing days.
8. **Next.** Save, schedule or stop, who, cost each month if known.
9. **Still open.**

When a source is missing, print it. `skipped: project access, not given. Query written and linted, not run.`

## Done means
One day was tested and one person followed, the gap to the interface has a reason, the cost is known, and the saved query says what it answers.

## Related skills
- Hand on results. Funnel counts to `funnel-analysis`. Paths CSV to `attribution-analysis`. Order ids to `data-reconciliation`. Assistant sessions to `ai-traffic-tracking`. Summary table to `marketing-dashboard`.
- The export is not linked. `ga4-setup`.
- Parameters are a mess. `ga4-audit`, with the inventory. `measurement-plan` for names.

## Limits
The queries follow Google's published export schema as of December 2026. They were written from the schema and were not run against a live dataset when this skill was written, so run each on one day and check the result before relying on it. Say whether a query was run or only written. Field names in older tables differ, and the reference file notes where.
