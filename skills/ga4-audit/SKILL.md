---
name: ga4-audit
description: Audit an existing Google Analytics 4 property and its tracking, covering collection, configuration, events and key events, revenue, traffic sources, data quality and governance, and return ranked findings with evidence plus a plain verdict on which numbers can be trusted today. Use when asked to audit GA4 or Google Analytics, review an analytics setup, check an inherited property, find out whether the data can be trusted, why GA4 looks wrong overall, whether key events or conversions are set up right, or for an analytics health check before a report, a migration or a new campaign.
metadata:
  version: 1.1.0
---

# GA4 audit

Most GA4 properties were set up once and never checked. An audit answers one question for the owner. Which of these numbers can I act on today, and what must be fixed before I trust the rest.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

The job has six parts. Set the scope, take an inventory, test the site, run 65 checks plus the block for this site type, score, write it up with a fix plan.

## Ground rules (never break)
- **Read only.** An audit changes nothing in GA4, the container or the site. It proposes, a person applies.
- **Ask first, every time**
  - Submitting a real form or placing a test order.
  - Activating a data filter, because filtered data is gone for good.
  - Removing a user, a link, a property or a key event an ad account may be using.
  - A data deletion request.
- **Never**
  - Enter a password or accept an invitation for the owner.
  - Copy personal data into the report. Say which page holds it and how many views, not the address or the email.
  - State a cause that was not seen. A guess is written as a question.
  - Fill a gap with an industry average. If the backend count is missing, R1 is unchecked.
- **Where facts come from, in this order.** The network request on the live site, the GA4 admin screens, GA4 reports and exports, the tag manager container, the store or CRM, then what the owner says. When two disagree, show both with their address and ask which is right. The store or CRM wins only on how many orders or leads there were.
- **Evidence mark on every finding.** Seen on the site, seen in the property, told, or not checked.

## 0. Start
Restate in four lines, then go.
1. The property, the site and every domain in the journey.
2. What the numbers are used for. Ad budget, monthly report, board figure.
3. What can be opened.
4. Known changes in the last year. Redesign, banner, platform move, agency change.

**The access decides the audit.**

| Access | What can be judged | What to do |
|---|---|---|
| GA4, container, site and backend | All 65 checks | Full audit |
| GA4 and site, no backend | All but R1, R3 against the record, R9, R10 | Ask for one export of ids, dates and values. No customer details needed |
| Exports or screenshots only | Reports side of E, S, Q and F where shown | Run the scan script, mark the rest unchecked, call the score provisional |
| Only the web address | C1 to C5, C9, C10, S5 | A site side check, not an audit. Say so in the title |

**The site type decides where to look hardest.**

| Type | Look hardest at | Usually `na` |
|---|---|---|
| Lead generation | E5 success trigger, R1 against the CRM, R9 spam, R10 every form, chat and call route | R4, R5, R7, R8 |
| Online store | All of R, F7 payment providers, C6 checkout domain | None |
| Subscription software | C6 between site and app, sign up against activation, `user_id` with no personal data in it | R7 |
| Publisher | C1, C5, Q2 bots, Q6 engagement, article template coverage | R4 to R8 |
| Bookings on another domain | C6, F6, F7, R10 | R7 |
| Several countries or brands | C2 each language, F3 and R5 currency, Q3 hostnames | None |

Each type has its own block of extra checks in `references/by-site-type.md`, 51 lines in all. Run the one or two that fit.

**The period.** The last 28 full days, ending three days ago so late data has landed. Then the same weekdays a year earlier, and 13 months by day for C8.

## 1. Inventory
Write these down before judging anything. Most findings are a mismatch between two lines here.
- **Property.** Name, id, time zone, currency, industry, created date, standard or paid.
- **Streams.** Each stream with its measurement ID and address. Two web streams on one site is a question.
- **On the site.** Every container ID, every measurement ID and every other analytics or ad tag found in source and network.
- **Key events.** Name, count in the period, counting method, whether an ad account imports it.
- **Events.** Full list with counts.
- **Custom dimensions and metrics.** Name, scope, parameter, whether any value has arrived.
- **Data filters.** Name, type and state.
- **Domains.** The cross domain list and the unwanted referral list.
- **Links.** Ads, Search Console, Merchant Center, BigQuery, with the account each points to.
- **People.** Count by role. Names stay out of the report unless the owner asks.
- **Change history.** The last twelve months of property changes and container versions.
- **Backend.** Orders or leads for the same 28 days, with the definition used.

## 2. Test the site
Do this before opening a report. If the tag fires twice, nothing after it matters.
1. Open a clean browser profile with no blocker. Open the network tab and filter on `collect`.
2. Load the home page. Touch nothing on the banner. Record the requests and `gcs`.
3. Accept. Record again without reloading.
4. Count `page_view` for each `tid`. One is right.
5. Visit one page of each template. Tick C2 off a list, not from memory.
6. Follow the money path across every domain, up to the last step before paying or sending.
7. With the owner's yes, complete one test. Otherwise mark E5, R2, R3 and R5 as read from data only.
8. Repeat steps 2 and 4 in a new profile and press reject.
9. Repeat steps 4 and 6 at phone width. Phone menus and sticky buttons often carry their own tags.

`tracking-debugging` has a script that reads a saved network log and counts all of this.

## 3. Run the checks
Work through `references/checks.md` in order. Each line gives where to look, the good state, the fault and the fix. Record a result for every id.

| Area | Ids | Points | The question it settles |
|---|---|---|---|
| Collection | C1 to C10 | 25 | Does each visit arrive once, whole, and only with consent |
| Configuration | F1 to F10 | 12 | Do the settings match the business |
| Events and key events | E1 to E10 | 18 | Does a key event mean something happened |
| Outcomes and revenue | R1 to R10 | 18 | Do the totals follow the record |
| Traffic sources | S1 to S9 | 12 | Is credit going to the right place |
| Data quality | Q1 to Q8 | 9 | Is the data clean and lawful to hold |
| Links and governance | G1 to G8 | 6 | Will it stay right |

**Scan the exports first.** Download the event list, the pages report and session source and medium, name in the first column and count in the second. The script finds spelling twins, email shapes in addresses, payment providers and your own domain as sources.

```
$ python scripts/scan_exports.py --events assets/sample-events.csv --pages assets/sample-pages.csv --sources assets/sample-sources.csv --own-domain example.com
Check  Suspect
C1     Page views for each session 4.02. Compare with one hand counted visit
E2     Event name 'Quote Sent' breaks the naming rules
E2     Same event, several spellings. form_submit 310, Form_Submit 122
F7     Payment provider as a source, paypal.com / referral, 5.1%
Q1     Personal data shape in a page address, 37 views. Row not printed here
Q1     Sensitive looking parameter in /reset, 12 views
Q4     (other) holds 12.8% of the rows' total
Q7     1 pages are split over several rows, such as /sofas
S1     (not set) holds 5.0%
S3     Same source, several spellings. newsletter / email 840, Newsletter / Email 310
S4     Own domain as a source, shop.example.com / referral, 8.4%

Suspects  11. Open each one in the property before it becomes a finding.
```

A suspect is not a finding. Open the row, read it, look at its landing pages, then decide. `paypal.com / referral` with sessions and no revenue may be people returning after a failed payment, which is a different fix.

**Then the block for the site type.** Each extra line names the scored check it belongs to. Record it there and let the worse result stand, so the score always rests on the same 65 ids. The same file lists twelve readings that settle most report side checks, and a table of patterns that name the cause.

## 4. Places a quick pass misses
- **The data filter in Testing.** It looks set up and removes nothing.
- **Tags inside other tools.** Landing page builders, chat widgets, review widgets, embedded forms and the store platform's own analytics app all load tags the container never shows.
- **The confirmation email.** Its "view your order" link can reopen the confirmation page and send the purchase again.
- **Create event and modify event rules.** They change data after it leaves the site, so preview looks right and reports do not.
- **The debug flag in live.** Real visitors are treated as debug traffic.
- **The second language or country site.** Often a copied theme with the first site's ID.
- **Site search terms.** People type emails and phone numbers into search boxes, and the term is stored.
- **Page titles.** Account pages that print "Hello, Jane" send the name with every page view.
- **Key events an ad account imports.** Unmarking one can stop bidding from learning.
- **An event renamed halfway through the year.** The year on year chart shows a collapse that never happened.
- **The logged in area.** Staff and customers inside an app can swamp a marketing site's engagement figures.
- **The 404 page.** Without a tag, broken campaign links stay invisible.

## 5. Score it
The score is a hint about where to start. Its weights and bands are this skill's own working values, so the verdict in step 6 decides what can be used, and it wins where the two differ. Save id and result to a CSV and run the scorer. `na` leaves the sum. `unchecked` leaves the sum and lowers coverage.

```
$ python scripts/score_audit.py assets/sample-results.csv
Area                            Score   Checked  Failed or partial
Collection                 18.3 of 25    9 of 9  C1, C6, C7, C10
Configuration               7.2 of 12  10 of 10  F1, F4, F6, F7
Events and key events      12.3 of 18  10 of 10  E1, E2, E3, E7, E8
Outcomes and revenue       16.5 of 18  10 of 10  R4, R8
Traffic sources             6.8 of 12    8 of 9  S1, S3, S4, S7, S8
Data quality                 4.2 of 9    7 of 8  Q1, Q4, Q6, Q7
Links and governance         3.8 of 6    6 of 8  G2, G5, G6

Raw score     69 of 100
Critical      C1, F7, S4, Q1, Q6 failed, so the score is held at 59 or below
Final score   59, Not for money decisions
Coverage      60 of 64 checks that apply, 94%

Fix first
  C1   critical  fail     One install of the tag for each property
  F7   critical  fail     Unwanted referrals
  S4   critical  fail     No self referral
  Q1   critical  fail     No personal data
  Q6   critical  fail     Engagement rate is believable
```

Use `python3` where `python` is not found. For a few checks, `--results C1=fail C2=pass` works without a file.

| Band | Final score | What it means |
|---|---|---|
| Reliable | 90 and up | Decide from it. Audit again in six to twelve months |
| Usable with care | 75 to 89 | Use trends and shares, know the listed caveats |
| Directional only | 60 to 74 | Compare weeks, do not move budget on it |
| Not for money decisions | Under 60, or any critical fail | Fix first, then restart the comparison from the fix date |

Partial means the good state holds for part of the site or part of the period. Half configured is partial. Configured and wrong is a fail.

**Severity**

| Level | Meaning |
|---|---|
| Critical | A number used for money decisions is wrong today, or personal data is being stored |
| High | A number misleads, or data is being lost for good |
| Medium | Reports are harder to read or will break with growth |
| Low | Tidiness |

Raise a severity one step when the affected number feeds ad bidding. Lower it one step when nobody uses the number and say so.

## 6. Trust verdict
The owner reads this first. One line each, no maybes.

| Numbers | Yes when | With care when | No when |
|---|---|---|---|
| Traffic totals | C1 to C6, Q2 and Q6 pass | Only C5, C7 or Q2 is partial | C1, C2, C3 or Q6 fails |
| Channel split | S1 to S6, F6 and F7 pass | S1, S2 or S7 partial | S4, S6 or F7 fails |
| Leads or orders | E4, E5, R1 to R3 pass | R1 gap steady, cause known | E5, R2 or R3 fails, or R1 is above the record |
| Revenue | The orders line is yes, R4 to R6 pass | R4 or R8 partial and written down | R5 or R6 fails |
| Year on year | C8 and G6 pass, no banner or ID change between | Changes dated and small | Any undated step |

When a critical check behind a line is unchecked, the verdict is "not known", never "yes".

## 7. Confirm with the owner, only when the answer changes the work
Recommended answer first. Ask once, in one list.
- **Is the second measurement ID on the site yours.** Assume it is a leftover and recommend pausing it.
- **Which total is the record for orders or leads.** Assume the store or CRM.
- **Does revenue include tax and shipping.** Assume whatever the finance report uses.
- **May one test lead or order be sent.** Recommend yes, with a name that says test.
- **Which regions must be asked for consent.** Not answered here. The owner or counsel decides.

## 8. The fix plan
Order by group, then by what unblocks the most. Collection before configuration before events before reports, because each fix changes the numbers the next is judged on.

- **Quick, minutes each.** Retention, unwanted referrals, unmark weak key events, currency, publish the Search Console reports, link BigQuery, start a change log.
- **Small, an hour or two.** Remove the second install, complete the domain list, fix twin event names, tag email templates, register dimensions.
- **Medium, a day or more with a developer.** Success based triggers, stable order ids, repeat protection, consent wiring, currency and value types.
- **Large.** A new tracking plan, rebuilt container, missing templates and payment routes.
- **Needs approval.** Activating a filter, removing users, deletion requests, changing a key event used in bidding, changing the time zone.

The method for the ten most common fixes, with the sign that each worked, is at the end of `references/by-site-type.md`.

Never apply two collection fixes on the same day. The effect of each must be readable in the daily chart.

## 9. The write-up
Findings are short nested bullets. The trust verdict, the score sheet and the action list are tables. Each finding appears once, in its own area, and is referred to by id elsewhere.

1. **Verdict.** Two sentences. What can be used today, what cannot.
2. **Trust table.** Five lines from step 6.
3. **Score sheet.** The script output with coverage.
4. **Scope.** Period, access, sources, pages tested, what was unchecked and why.
5. **Findings by area**, worst first, in this shape.
   - **F7. Payment provider is credited with sales.** Critical. Seen in the property.
     - Proof. Session source and medium, 1 to 28 November, row `paypal.com / referral`, 402 sessions.
     - Effect. Those orders are taken from the channel that earned them.
     - Fix. Add the domain to unwanted referrals. Five minutes, GA4 editor.
     - Proof it worked. A test purchase in a new browser profile keeps its first source, and the row shrinks week by week. Returning buyers can still be credited to the provider until the lookback window has passed.
6. **What passed.** One line for each area, so the owner knows it was looked at.
7. **Action list.**

| # | Check | Action | Who | Effort | Expected effect | Proof it worked |
|---|---|---|---|---|---|---|
| 1 | C1 | Remove the theme's snippet | Developer | 30 minutes | Page views fall by about half on the fix date | One `page_view` for each load |

8. **Numbers to restate.** Which dates are wrong, in which direction, by about how much.
9. **Still open.** Questions, missing access, checks to rerun.

**Short version for a client.** Verdict, trust table, the first three fixes, what is needed from them. One page.

## 10. Done means
- Every one of the 65 ids has a result, and every `unchecked` a reason.
- The block for the site type was run, and its findings sit under their scored ids.
- Every fail has an address or report name, dates and the exact value seen.
- No personal data in the write-up.
- The five trust lines are filled.
- After fixes, steps 2 and 3 are rerun for the failed ids only, two days later for reports, and the score is run again. The first score is kept beside the second.
- Each fix has a dated line in the change log.

## Missing sources
Print one line for each source that was not available, in this form. `skipped: BigQuery, not linked. Q4 and R3 judged from the interface.`

| Optional source | What it adds |
|---|---|
| Backend export with ids | R1, R3, R9, R10. The single most useful extra |
| Container export | Unused and doubled tags. Run the linter in `gtm-setup` |
| Saved network log | Proof for C1, C3 to C6 |
| BigQuery export | Exact repeats, parameter types, no hidden rows |
| Search Console | S9 |
| Ad account access | S6 and G8 |

## Worked example
Three of eleven findings from an audit of a made up furniture store.

| # | Area | Finding | Evidence | Severity | Fix | Effort |
|---|---|---|---|---|---|---|
| 1 | Collection | The theme and the tag manager container both load the Google tag, so every page view is counted twice | Seen on the site | Critical | Remove the theme snippet, keep the container | Low |
| 2 | Traffic sources | The payment provider is the source for 31 percent of revenue | Seen in the property | Critical | Add the provider to unwanted referrals | Low |
| 5 | Configuration | Event data retention is 2 months | Seen in the property | High | Set 14 months. Lost months cannot be recovered | Low |

Verdict given. Traffic totals no, about double. Channel split no for revenue. Orders with care, 9 percent under the store. Revenue with care.

## Illustration, reading the checks for a large retailer
A made up furniture chain sells online and through stores in twelve countries. The point is which checks carry the weight for a business of that shape.
- **C2 and C3** come first. Each country site is a chance to miss a template or reuse an ID.
- **R1** needs its scope written down. Store sales never pass through a website tag, so the record must be online orders only.
- **R5** is critical because several currencies are in play.
- **R7** matters more than usual. Furniture is sold in variants and sets, so one id rule must hold from product page to feed.
- **S2** needs care. People who saw a product in a shop come back by typing the brand, and that visit is honest Direct.

## Practical notes
- Retention limits explorations, not standard reports. Read old trends in the standard reports.
- When a report shows a threshold notice, widen the dates and drop demographic columns first. If user id is collected, try the device based identity for the reading and switch back.
- Preview mode proves what the container did. Only the request proves what left the browser.
- Two events a few milliseconds apart mean two triggers. Two events seconds apart mean a reload or a redirect.
- An engagement rate that jumps to near 100 percent on one date dates the second install to the day.
- A blocker in your own browser is the most common false alarm. Check in a clean profile first.
- Report totals for the last two days still move. Do not quote them.

## Related skills
Next step by finding. Hand over the findings file and the results CSV.
- C and E faults, one event at a time. `tracking-debugging`, then `gtm-setup`.
- Failed R1 or R3. `data-reconciliation` with both exports.
- Failed C4. `consent-mode`.
- Failed S1, S3, S7. `utm-tracking`.
- F faults. `ga4-setup`.
- No plan to audit against. `measurement-plan` before anything is rebuilt.
- Once the trust lines you need say yes, or with care and the caveat written down. `attribution-analysis` and `analytics-reporting`.

## Limits
Say which access was available and which areas rest on what the owner said. The ranges in the checks are working ranges to start from, not thresholds published by Google. Screen names follow GA4 as described in December 2026 and move often. The score ranks problems inside one property. It is not a benchmark against other companies.
