---
name: data-reconciliation
description: Explain why two systems report different numbers for the same thing and decide which one to use, covering GA4 against the store or CRM, GA4 against Google Ads or Meta, ad clicks against sessions, Search Console against GA4 and the GA4 interface against BigQuery, with a script that matches orders by id and shows what is missing, doubled or valued differently. Use when asked why GA4 does not match Shopify, the backend, the CRM, Google Ads, Meta or Search Console, why revenue or conversions differ between tools, which number is right, what gap is normal, or to reconcile analytics orders with real orders.
metadata:
  version: 1.1.0
---

# Data reconciliation

Two tools never agree, and they are not supposed to. Each counts different people, on different dates, by different rules. The job is to line the definitions up, explain the gap that remains and name one system of record for each number.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **Explain, never adjust.** No number is scaled, topped up or averaged to make two tools agree.
- **Ask first**
  - Requesting any export that holds names, emails or addresses. Ids, dates and values are enough.
  - Changing a definition used in a published report.
  - Marking orders as tests or removing them from the record.
- **Never**
  - Open, store or repeat customer details found in an export. Ask for a version without them.
  - Call a gap normal without a cause and a size.
  - Invent a consent decline rate. Read it from the banner or write "unknown".
- **Where facts come from.** The finance or store system for money, the CRM for leads, each tool's own export for its own claim, the tool's help page for how it counts. If finance and the store disagree, stop. That is a question for the owner before analytics is compared with either.

## 0. Start
1. The two numbers that disagree, with the tool, the report and the dates for each.
2. What the number is used for. A board report, ad bidding, a commission payment.
3. What can be exported. Order or lead lists with ids from both sides are best.
4. Changes in the period. A banner, a checkout change, a new payment method.

**The pair decides the route.** Definitions, tests in order and how to read them, for each pair, are in `references/pairs.md`. The checks that hold for every pair, with fault and fix, are in `references/checks.md`. Run its export, date and key groups before the matcher.

| Question asked | Pair | Best material |
|---|---|---|
| GA4 shows fewer orders | GA4 and store | Both lists with order ids |
| Google Ads claims more | Ads and GA4 | Conversion time column, windows |
| Meta says twice as many | Platform and GA4 | Click only and view figures apart |
| Clicks but no sessions | Clicks and sessions | By campaign and device |
| Search Console is higher | Search and GA4 | Monthly, Google only |
| My query does not match | Screen and raw export | The query and the report's address |
| Two dashboards differ | Report and report | Both formulas and filters |

**The use decides how far to go.** A commission or a tax figure needs every record explained. A budget call needs the direction, the size and the cause of the largest piece. A curiosity needs one paragraph.

## The method
1. **Write the claim.** Tool, report, metric name exactly as printed, dates, time zone, filters, the number, when it was read.
2. **Align before comparing.** Work down the table. Fix each difference by re exporting, not by arithmetic.
3. **Check the direction.** The expected gaps table says which side is normally higher. A gap the wrong way is a fault.
4. **Work out the share.** Matched records divided by the record.
5. **Match record by record** when both sides can export ids. Run the script, do not compare two lists by eye.
6. **Find the pattern in what is missing**, then in what is extra. They have different causes.
7. **Open ten.** Read five missing and five matched records in full. Payment, device, time, route. The pattern is often plain in ten rows.
8. **Prove the largest cause** with one test order or one filtered comparison.
9. **Build the bridge** and name what is left over.
10. **Name the system of record** and the gap to expect from now on.
11. **Set the watch.** Which day the gap is checked, and how far it may move before someone looks.

## Align before comparing
| Check | Question |
|---|---|
| Dates and time zone | Same days, same time zone, and is the order dated at purchase or at payment |
| What counts | Orders or items, with test orders, cancelled orders and refunds in or out |
| Value | With tax, shipping and discounts or without, and in which currency |
| Where it came from | Web only, or also phone orders, shop sales, the app and renewals |
| Who is counted | Everyone, or only visitors who accepted cookies |
| Date of credit | The day of the sale, or the day of the ad click that led to it |

## Expected gaps
| Pair | Normally | Why |
|---|---|---|
| GA4 orders against the store | GA4 lower | Declined cookies, blockers, buyers who never return from the payment page, orders taken off the site |
| Ad platform conversions against GA4 | Platform higher | The platform also credits ad views and other devices, and dates the sale to the click |
| All ad platforms added up against the store | The sum higher | Each platform claims the same sale |
| Ad clicks against GA4 sessions | Clicks higher | Visitors leave before the tag loads, decline cookies or click twice |
| Search Console clicks against GA4 organic sessions | Either way | Search Console counts Google clicks only and needs no consent. GA4 counts every search engine and needs the tag to run |
| GA4 interface against the BigQuery export | Interface a little different | The interface estimates user counts and can add modelled data. The export is raw |
| CRM leads against GA4 leads | Either way | The CRM has phone and email leads and removes spam. GA4 has every form send that was tracked |

## Is this gap acceptable
Working lines to start from. Replace them with your own steady figure after two or three months.

| Capture share of web orders | Reading | Do |
|---|---|---|
| Over 100 percent | Repeats, tests or another store | Fault. Fix before any report |
| 95 to 100 | Very good, or repeats are hiding misses | Check that repeats are zero |
| 85 to 95 | Usual where some visitors decline | Write the cause down, watch it |
| 70 to 85 | Something besides consent is likely | Find the pattern |
| Under 70 | A route is missing | Test each payment method and device |

Any share that moves by more than about 5 points in a month is a finding, even inside a good band.

## The order matcher
Export orders from the store and transactions from GA4 for the same dates and run this from the skill's folder. Sample files are in `assets`.

```
$ python scripts/reconcile_orders.py --backend assets/sample-backend-orders.csv --analytics assets/sample-ga4-transactions.csv --by payment_method
Backend orders               60   value 8,891.93
Analytics rows               52, 50 different ids   value 7,595.82
Matched by id                49   capture rate 81.7% of backend orders
Missing from analytics       11   value 1,630.89
In analytics, not backend    1   value 1.00
Counted more than once       2 ids, 2 extra rows
Value differs on a match     3 orders, analytics minus backend -82.53

Missing ids                  1006, 1025, 1030, 1032, 1034, 1044, 1045, 1047 and 3 more
Extra ids                    test-001
Repeated ids                 1012, 1038
Value gap ids                1007, 1023, 1041

Missing orders by payment_method
  payment_method           Orders  Missing  Missing rate
  paypal                       10        8         80.0%
  card                         36        3          8.3%
  klarna                       14        0          0.0%

Verdict                      Capture rate 81.7% against a working line of 90%. Next steps
                             1. Stop the purchase event firing again on reload or on a second tag.
                             2. Check the extra ids for test orders, another store or a different date cut off.
                             3. Look at the missing orders by payment method, device and browser to find the pattern.
                             4. Agree one definition of value. Tax, shipping, discounts and currency are the usual gaps.
```

Use `python3` where `python` is not found. Column names differ between tools, so the script takes `--backend-id`, `--backend-value`, `--analytics-id` and `--analytics-value`.

How to read this run. Eight of ten orders paid through one provider never reached GA4, while card orders are almost complete. Buyers are not returning from that provider's page to the confirmation page. That one fault explains most of the gap. The repeats and the three value gaps are separate, smaller faults.

## Places a careless match misses
- **Ids with decoration.** `#1001` and `1001`, or an internal id against the number the customer sees.
- **Repeats that hide misses.** 100 against 100 can be 90 matched and 10 counted twice.
- **Orders edited after purchase.** The store shows today's total, GA4 the total at checkout.
- **Refunds.** Taken off the store total by default in some reports and never sent to GA4.
- **Gift cards and store credit.** A sale in one system, a payment method in the other.
- **Marketplace and shop orders** listed beside web orders in the same export.
- **Subscription renewals.** Real revenue with no visit.
- **Currency.** The store in the buyer's currency, GA4 converted.
- **Midnight.** A time zone gap moves orders between days and disappears over a month, except at the edges.
- **Threshold and sampling notices** on the analytics side.

## The bridge
Write the explanation as a bridge the owner can follow.

| Line | Orders |
|---|---|
| Store orders | 60 |
| Lost on the payment redirect | minus 8 |
| Lost to consent and blockers | minus 3 |
| Orders GA4 should hold | 49 |
| Counted twice | plus 2 |
| Test order | plus 1 |
| Rows in GA4 | 52 |

Checks on a bridge.
- [ ] Every line has a cause that was tested or is marked inferred.
- [ ] No record sits in two lines.
- [ ] The remainder is shown, even at zero. Ideally it is under about 2 percent of the record.
- [ ] Value has its own bridge if value is what matters. Tax, shipping, discount, currency, refunds.

A worked value bridge, clues to read in ten records, the monthly watch and wording for the owner are in `references/checks.md`.

## System of record
| Number | Record | Use the other tools for |
|---|---|---|
| Orders, revenue, refunds | The store or finance system | Nothing. This is the number |
| Leads and their quality | The CRM | Nothing. This is the number |
| Where visits and sales came from | GA4 | Shares and trends, applied to the record's totals |
| Results inside one ad platform | That platform | Comparing ads and audiences within it |
| Google search demand | Search Console | Queries and pages |

## Judge the explanation
The answer stands when alignment and matching hold and the largest cause is proven. Until then call it provisional and say which part is missing.

| Part | Holds when |
|---|---|
| Alignment | All six checks done, none assumed |
| Matching | By id on both sides. By day only gives an outline |
| Causes | Largest cause proven, others with evidence |
| Remainder | Under about 2 percent |
| Going forward | Record named, gap band and check date set |

## Fixes by cause
| Cause | Fix | Effort | Who |
|---|---|---|---|
| Time zone or filter | Re export, correct the setting at a month end | Low | Analyst |
| Id decoration | One format at the tag | Low | Developer |
| Repeats | Send once for each order, `ecommerce-tracking` | Medium | Developer |
| Payment redirect | Provider on unwanted referrals, then a server sent purchase | Low, then high | Analyst, developer |
| Value definition | One written definition, one change date | Medium | Finance and developer |
| Consent update not arriving | `consent-mode` tests | Medium | Developer |
| Honest decline and blockers | None. Record the share and use GA4 for proportions | None | Owner |

## Illustration, a shop with stores and a site
A made up sportswear brand sells on its own site, in its app, in its stores and through other retailers.
- A finance total for a month covers every route. GA4 on the site covers one.
- The first bridge line is not consent. It is "orders that never touched the site", and it can be the largest.
- App orders are in GA4 only if the app sends to the same property.
- Only web orders against web purchases can be matched by id.

## Confirm with the owner, only when it changes the work
- **Which system is the record.** Recommend finance or the store.
- **Revenue with or without tax, shipping and refunds.** Recommend finance's version, written once.
- **Can both exports include the order id.** Recommend yes, with no customer details.
- **What gap is acceptable.** Recommend the steady share of the last three months, give or take 5 points.

## Rules that matter
- Never average two tools to get a third number.
- Never report the bigger number because it is bigger.
- A normal gap has a known cause and a steady size. Write both down.
- When the gap is in the wrong direction, stop and find the fault before any report goes out.
- The line of 90 percent in the script is a working line to start from. Set your own once the steady gap is known.

## Output format
Findings are short bullets. The alignment list, matcher output, bridge and action list are tables.
1. **Answer.** Which number to use, how big the gap is, the main cause.
2. **The two claims** as written in step 1, and whether the direction is expected.
3. **Alignment.** Check, side A, side B, same, differs or not checked.
4. **Matcher output.**
5. **Bridge**, with the remainder.
6. **Findings**, largest first. What, how many, proof, cause, how sure.
7. **Actions.** Number, action, who, effort, records it should recover.
8. **System of record** and the gap to expect, with the next check date.
9. **What does not hold and still open.**

When a source is missing, print it. `skipped: GA4 transaction list, not supplied. Compared by day only.`

## Done means
Both numbers can be reproduced from the notes by someone else, the bridge closes with a small stated remainder, one record is named, and a date is set to look at the gap again.

## Related skills
- Repeats, values or missing payment routes. `ecommerce-tracking`, with the id lists.
- One broken event. `tracking-debugging`.
- Platform claims against sales. `conversion-tracking` first, then `attribution-analysis`.
- Many faults at once. `ga4-audit`.
- Raw lists. `ga4-bigquery` has a query for repeated ids.
- Consent. `consent-mode`.

## Limits
Say which numbers were exported and which were read off a screen. Without ids on both sides the gap can be explained only in outline. Consent and blocker losses are inferred from what remains unless the banner's own decline rate is known.
