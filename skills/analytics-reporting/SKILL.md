---
name: analytics-reporting
description: Write a weekly or monthly marketing performance report that leads with the conclusion, compares like for like periods, explains what drove each change, is honest about misses and ends with actions that have an owner and a date, with a script that works out period over period and year over year changes from daily data. Use when asked to write an analytics report, a monthly marketing or SEO report, a client report, a performance summary for a manager or board, to compare this month with last month or last year, to turn GA4 numbers into insights, or to explain what the numbers mean and what to do next. Use it whenever period totals or daily numbers are shared for a report, even when the percent changes look easy to do by hand, because it runs the comparison script.
metadata:
  version: 1.1.0
---

# Analytics reporting

A report is read by someone with five minutes who needs to know three things. Are we on track, why, and what happens next. Most reports answer with forty charts. This skill writes one page that a busy owner can act on, with every number worked out, not read off a screen.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **Draft, then a person sends.** A report goes to nobody without a yes.
- **Ask first**
  - Sending or sharing it, inside or outside the company.
  - Changing a definition, a target or a status rule used last time.
  - Naming a person or a supplier as the cause of a miss.
- **Never**
  - Invent a target, a baseline or an industry average.
  - Choose the comparison that flatters. Show both, previous and last year, every time.
  - Leave a miss out, or put it only in a footnote.
  - Claim a result for work done after the change began.
  - Print names, emails or order details of customers.
- **Where facts come from.** The store or CRM for sales and leads, ad accounts for spend, GA4 for where visits came from, Search Console for search, the work log for what was done. When two disagree, use the record, footnote the other. If the record itself is in doubt, stop and ask.

## 0. Start
1. Who reads it and what they decide from it.
2. The goal for the period and the KPIs agreed in the measurement plan.
3. The data on hand, its dates and what changed in tracking or on the site in the period.
4. What was done in the period. Campaigns, pages, fixes.

**The reader decides the length and the words.**

| Reader | Length | Lead with | Leave out |
|---|---|---|---|
| Owner | One page | Money in against money out, decision needed | Tool terms |
| Board | Half a page | Year against plan, one risk, one ask | Channels, unless money moves |
| Marketing team | One to two pages | What to keep, change, stop | Praise |
| Client | One page and a table | Their goal, in their words | Your hours |
| Sales lead | Half a page | Accepted leads by source | Traffic |

**The rhythm decides the depth.** Weekly is five lines and looks for faults. Monthly explains. Quarterly decides. Do not write a monthly report every week.

Templates for each, plus a bad month, a first report and a campaign wrap up, are in `references/templates.md`.

## 1. Check the data before reading it
- [ ] Every day in both periods has rows.
- [ ] The periods are whole weeks and hold the same weekdays.
- [ ] The last days have settled. Leave out two or three if not.
- [ ] No tag, banner, filter or definition changed between the periods. If one did, the affected KPI is not judged.
- [ ] GA4 leads or orders sit at the usual share of the record.
- [ ] Movable holidays, sales and outages are listed for both periods.
- [ ] Last report's numbers still match when pulled again. If not, say why.

A failed line goes into the data notes. When it could change how a KPI reads, that KPI gets no status. The full list, with the fault and fix for each, is D1 to D14 in `references/checks.md`. Run all of it for a monthly or quarterly report, and the seven above for a weekly note.

## 2. Do the sums
Export one row for each day and run this from the skill's folder. A sample is in `assets/sample-daily.csv`.

```
$ python scripts/compare_periods.py assets/sample-daily.csv --days 28 --ratio leads/sessions
Current period        2026-11-02 to 2026-11-29, 28 of 28 days with data
Previous period       2026-10-05 to 2026-11-01, 28 of 28 days with data
Same days last year   2025-11-03 to 2025-11-30, 28 of 28 days with data (364 days back, weekdays line up)

Metric                      Current     Previous    Change    Last year    Change
sessions                     30,952       28,918     +7.0%       25,178    +22.9%
leads                           711          686     +3.6%          589    +20.7%
pipeline_value              138,393      135,812     +1.9%      123,738    +11.8%
leads per sessions            2.30%        2.37%     -3.2%        2.34%     -1.8%

Note                  leads per sessions moved -0.08 percentage points against the previous period.
```

Use `python3` where `python` is not found. The script warns when a period is not whole weeks, when days are missing and when a percent sits on a small base. Rates come from the period totals, never from averaging daily rates.

When you only have totals for each period, type them in and skip the file. Write each number without commas.

```
python scripts/compare_periods.py --current sessions=30952 leads=711 --previous sessions=28918 leads=686 --last-year sessions=25178 leads=589 --ratio leads/sessions
```

The script does totals. Add three reads by hand.
- **Usual range.** Highest and lowest of the last eight or more like weeks. A change inside it is normal movement. Say so.
- **Count behind the rate.** 2.30 percent of what.
- **Days of difference.** A month with an extra weekend changes a shop's total with no cause at all.
- **Mix.** A total rate can fall while every channel's rate holds. N8 in `references/checks.md` has a worked example.

The scorecard rows for each kind of business, and how to read each source, are in the same file.

## 3. Set the status
Use the rules in the templates file, fixed before looking.
- One status for each KPI, never "slightly amber".
- No target. Use the usual range and offer a target as an open question.
- A status is about the KPI. Work that went well on a KPI that fell is still behind.

## 4. Find what drove it
The few changes that explain most of the move, usually two or three. `references/checks.md` has an eight step route to the driver, with volume and rate worked apart. For each.
1. **What** moved, in counts.
2. **Where.** Channel, then page, device or product. Use `traffic-drop-analysis` and its breakdown for a large move.
3. **Why**, with its evidence word from the table. Because, most likely, may be, not known.
4. **So what.** What it means for the goal if it goes on.

Tests for a claimed cause.
- [ ] It began before the change, not after.
- [ ] It touches the part that moved.
- [ ] The parts it does not touch stayed level.
- [ ] Last year's same weeks do not show the same move.

Eight more tests, C1 to C12 in all, are in `references/checks.md`. Use them for any cause that moves money.

## 5. Tie work to results
| Work | Say |
|---|---|
| Done this period, effect visible in the part it touched | What changed there, with counts and dates |
| Done this period, too early | "Read on" and a date |
| Done, no effect | "No effect seen", and keep, change or stop |
| Moved, nothing was done | "Not our work", and the likely cause |
| Not done | Why, and the new date |

## The report on one page
| Part | What it holds |
|---|---|
| Headline | One sentence. The result against the goal |
| Scorecard | Each KPI with this period, the previous one, the change, last year and its status |
| What drove it | Two or three changes, each with where, why and how sure |
| What we did | The work in the period, tied to results where the evidence allows |
| What is next | Actions with an owner and a date |
| Data notes | What makes any comparison unfair, and what is not known |

## Worked example
Written from the script output above for a made up bookkeeping firm.

> **Headline.** Leads grew 3.6 percent on the previous four weeks and 20.7 percent on last year, but more slowly than traffic, so the lead rate slipped.
>
> **Scorecard.** Sessions 30,952, up 7.0 percent. Leads 711, up 3.6 percent. Pipeline value 138,393, up 1.9 percent. Lead rate 2.30 percent, down 0.08 points.
>
> **What drove it.** Traffic grew faster than leads. The new visitors are converting below the site average. Which channel brought them is the first thing to check, because it decides whether this is a page problem or a traffic quality problem. Confidence, one source only.
>
> **What is next.** Split sessions and leads by channel for both periods, owner analytics lead, by Friday. Review the two landing pages that took most of the new traffic, owner content lead, by the 12th.
>
> **Data notes.** Both periods are complete and hold the same weekdays. No tracking changes in either period.

## From number to insight
| Weak | Strong |
|---|---|
| Sessions were 30,952 | Sessions rose 7 percent, nearly all from one channel |
| Bounce rate improved | More visitors reached the pricing page, which is the step before a lead |
| Leads are up | Leads are up 25, and 19 of them came from the page rebuilt on the 4th |
| Traffic is down due to seasonality | Traffic is down 12 percent. The same weeks last year fell 11 percent |
| We recommend improving conversion | Shorten the quote form from nine fields to five, owner named, by a date |

## 6. Write it
- Headline last, at the top. It holds a result, a comparison and a cause.
- The decision needed goes second.
- One idea in a sentence. One number in a sentence where possible.
- Round. 31 thousand visits, 2.3 percent, 138 thousand.
- Every technical word is replaced or explained once.
- Actions start with a verb and have one owner. "Marketing" is not an owner.
- A chart only when the shape matters. Its title says what it shows. "Leads rose after the form was shortened."
- Read it aloud. Cut what you would not say.

Before judging it, tick H1 to H9 and W1 to W12 in `references/checks.md`.

**Read it as the reader would.** Three questions, answered without scrolling. Are we on track. Why. What do you need from me.

## Places a careless report misses
- Percent and points mixed up.
- Rates averaged over days or channels.
- Users added over weeks.
- "Conversions" that are clicks in one table and orders in another.
- An ad platform's revenue set beside the store's.
- A record that is only the longest month.
- The best channel being the smallest.
- A fall that began in the last report's period and was not mentioned then.
- Refunds that arrived after the last report.
- An action from last month that quietly vanished. List last month's actions with done, late or dropped.

## Judge it before it leaves
Say in words which lines hold. A wrong number, an unsupported "because", a hidden miss or a headline that leaves the reader's questions open sends it back.

| Part | Holds when |
|---|---|
| Right numbers | Script used, three rechecked at the source, data list passed |
| Conclusion first | Headline and decision answer the reader's three questions |
| Causes | Evidence word fits the evidence, tests passed |
| Honest | Misses, unknowns and last month's actions shown |
| Actions | One owner, one date, expected effect each |
| Short | Fits the length for this reader |

## Illustration, the same month told twice
Think of a made up gym chain in January, when many people join gyms. The numbers are illustrative.
- **Weak.** "Record month. Sign ups up 60 percent on December thanks to our new campaign."
- **Strong.** "1,600 joined, against 1,000 in December and 1,550 last January. The rise is the season. The campaign's own regions grew no faster than the others, so we see no effect yet. Read again on 15 February."
- The second is less pleasant and is the one that saves next year's budget.

## Confirm with the owner, only when it changes the work
- **Who reads this and what do they decide.** Recommend the owner version if unknown.
- **What is the target.** Recommend the usual range until one is agreed.
- **Did anything change in tracking.** Recommend asking every time.

## Rules that matter
- Conclusion first. A reader who stops after one line still has the answer.
- Compare whole weeks with whole weeks. Calendar months differ in length and in weekends.
- Give the count beside any percent on a small base.
- Say percent for relative change and points for a change in a rate.
- Report the misses with the same care as the wins.
- Never claim a result for work that the timing does not support.
- Use the same definitions every period. When one changes, say so at the top.
- Search and analytics data arrive late. Do not report the last two days as final.

## Output format
Scorecard and actions are tables. Everything else is short prose or bullets, one page in all.
1. **Headline.**
2. **Decision needed**, with a recommendation, or "none".
3. **Scorecard.** KPI, now, previous, change, last year, change, target, status.
4. **What drove it.**
5. **What was done** and what did not work.
6. **Next.** Action, owner, date, expected effect.
7. **Last period's actions.** Done, late or dropped.
8. **Data notes.**
9. **Open questions**, each with a recommended answer.

When a source is missing, print it in the data notes. `skipped: CRM export, not supplied. Leads are GA4 counts, quality not known.`

## Done means
Three numbers were rechecked at the source, each cause carries the right word, every action has an owner and a date, someone else understood it in five minutes, and a person approved the sending.

## Related skills
- No agreed KPIs. `measurement-plan`.
- A KPI fell and the cause is open. `traffic-drop-analysis`, or `funnel-analysis` when traffic held.
- Two totals disagree. `data-reconciliation`.
- Where the next money goes. `attribution-analysis`.
- The reader wants a live view. `marketing-dashboard`, with the scorecard as its top row.

## Limits
Say where each number came from and which were worked out by the script. A report explains what the data shows. Where a cause is a guess, it is labelled as one. Without a target or a baseline, status cannot be judged, so ask for one or propose it as an open question.
