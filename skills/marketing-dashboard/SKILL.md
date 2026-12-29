---
name: marketing-dashboard
description: Design or review a marketing or analytics dashboard so it answers one question on one screen, covering the dashboard type, layout, KPI tiles with comparisons, date ranges and filters, the right chart for each question, colour that works for colour blind readers, number formatting, data freshness and a checklist before it ships. Use when asked to build or design a dashboard, a KPI dashboard, a Looker Studio, Power BI or Tableau report, a client reporting dashboard, which chart to use, how to lay out KPI tiles, why a dashboard is confusing or slow, or to review an existing dashboard.
metadata:
  version: 1.1.0
---

# Marketing dashboard

A dashboard is one screen that answers one question at a glance. Most fail because they answer none. Thirty tiles, no comparisons, six chart types. This skill designs the screen from the question down and checks it before anyone builds.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **Design first, build after a yes.** Show the sketch and the tile list before anything is made.
- **Ask first**
  - Removing a tile or a dashboard somebody uses. Offer to move it to an archive page.
  - Sharing outside the company or by open link.
  - Changing a formula that feeds published figures.
  - Connecting an account or a database.
- **Never**
  - Fill a sketch with made up results that could be taken for real. Mark samples "sample".
  - Hide a missing source by leaving the tile at zero. Zero and "no data" are different.
  - Show names, emails or single customers on a shared screen.
  - Add platform totals together.
- **Where facts come from.** The measurement plan for definitions, the system of record for each number, the source's own status for freshness, the readers for what they do with it. If two sources give one KPI, pick the record with `data-reconciliation`. Never show both without a label.

## 0. Start
1. Who looks at it, how often and what they do after looking.
2. The one question it answers, written as a sentence. "Are we getting more qualified leads for the same spend."
3. The data sources, how fresh each is and the tool it will be built in.
4. The screen it will be seen on. A laptop, a wall screen, a phone, a PDF.

| Job | Do |
|---|---|
| New dashboard | Whole method |
| "Make it clearer" | Review steps in `references/blueprints.md`, then the checks in `references/review-checks.md`, then redesign the top row first |
| "It is slow" | Data grain, number of live queries, blends. Looks come second |
| Which chart | The chart table, one answer, one reason |
| A client's monthly page | Client type, with the written report beside it |
| "Put everything on it" | Ask for the decision. Offer one dashboard for each question and a link to detail |

**The place decides the design.**

| Seen on | Change |
|---|---|
| Laptop | Full layout below |
| Wall screen | Three numbers, one trend, no filters, letters readable from across the room |
| Phone | One column, KPI tiles first, tables cut to five rows |
| PDF or slide | No hover, so definitions and values are printed |

## The method
1. **Pick the type.** It sets everything else.
2. **Write the question** as the subtitle. If two questions are needed, build two dashboards.
3. **Choose the KPIs**, usually three to five, for the top row, taken from the measurement plan.
4. **Give each KPI a comparison.** Previous period, last year or target.
5. **Add one main trend chart** and only the supporting views that explain the KPIs, usually two to four.
6. **Pick each chart from the question it answers**, using the table.
7. **Set ranges, filters and freshness.**
8. **Run the checklist**, then build.

9. **Lint the design sheet** and judge it.
10. **Prove three numbers.** Each matched to its source by hand.
11. **Ten second test** with someone who did not build it.
12. **Look again after a month.** Which tiles changed a decision. Offer to archive the rest.

Layouts for six common jobs, alert lines, joining sources and how to review an existing dashboard are in `references/blueprints.md`. The 74 review checks, how to prove a number and definitions to print are in `references/review-checks.md`.

## Pick the type
| Type | Job | What it needs |
|---|---|---|
| Monitoring | Is something broken right now | Status first, alerts, few charts, red only for real alarms |
| Performance | Are we on track | KPI row, trend, comparison with target and last period |
| Analysis | Why did it change | Date range, filters, breakdowns, drill down |
| Client report | What happened and what is next | KPI row, one trend, plain titles, notes in words |

## Choose the top row
Each candidate has to pass all five.
- [ ] A reader can name what they would do if it moved.
- [ ] Its definition is in the plan.
- [ ] It changes within the rhythm of the dashboard. Monthly numbers do not belong on a daily screen.
- [ ] It has a fair comparison.
- [ ] It comes from the record for that number.

Pair any number that can be gamed with its check. Leads with accepted share. Spend with cost for each result. Revenue with margin or refunds. Eight pairs are in `references/review-checks.md`.

## Layout
The most important number goes top left. General at the top, detail below.

```
+---------------------------------------------------------------+
| Title and the question          Date range | Compare | Filters |
+---------------+---------------+---------------+---------------+
| KPI           | KPI           | KPI           | KPI           |
| value         | value         | value         | value         |
| vs previous   | vs previous   | vs previous   | vs target     |
+---------------+---------------+---------------+---------------+
| Main trend over time, with the comparison line                |
+-------------------------------+-------------------------------+
| Breakdown by channel          | Top pages or campaigns        |
+-------------------------------+-------------------------------+
| Needs attention. A short table of what fell, with a note      |
+---------------------------------------------------------------+
| Data up to which day | Sources | Definitions                  |
+---------------------------------------------------------------+
```

## KPI tiles
Every tile carries six things.

| Part | Example |
|---|---|
| Name in plain words | Qualified leads |
| Value, shortened to three or four digits | 1,284 or 12.4K |
| Period | Last 28 days |
| Comparison with sign and arrow | Up 8.1 percent on the previous 28 days |
| Which direction is good | Marked, because fewer errors is good and fewer leads is not |
| Definition on hover or in a footnote | Leads the sales team accepted |

A good tile reads "Organic clicks, 12.4K, up 8.1 percent on the previous 28 days". A bad tile reads "12,437" on a green background.

**Which comparison**

| Use | When |
|---|---|
| Previous period | Stable business, weekly rhythm |
| Same period last year | Season matters |
| Target or plan | One exists and someone owns it |
| Usual range | Monitoring. Show the band, colour only outside it |

## The right chart
| Question | Use | Avoid |
|---|---|---|
| How do categories compare | Bars, sorted, sideways when labels are long | Pie, radar |
| How did it change over time | Line. Columns when there are few periods | Stacked areas with many series |
| What share of the whole | One stacked bar. A pie only with a few parts and one clear leader | Donut with many slices |
| Are we on target | Bullet bar against the target | Gauge, dial |
| How are two measures related | Scatter | Two lines on two axes |
| Many series over time | Small charts side by side, or one coloured line and the rest grey | A tangle of lines |
| Exact values matter | A table | Any chart |

Bars start at zero. Lines may not, but say so. Never use two different vertical axes on one chart. Split it into two charts that share the time axis.

## Colour and numbers
- One meaning for each colour across the whole dashboard. Paid Search is the same colour in every chart.
- Up to seven series colours. More than that, group them or change the chart.
- Never rely on colour alone. Add labels at the line ends, shapes or patterns. Some readers cannot tell red from green.
- Keep red and green for status, not for series.
- Highlight one series and grey the rest when one thing is the story.
- Shorten large numbers and keep the precision the decision needs. 12.4 percent, not 12.4381 percent.
- Write percent change and percentage points differently. "Up 1.2 points, from 3.1 to 4.3 percent."
- When the base is tiny, show the count beside the percent. From 2 to 8 is "plus 6", not only "300 percent".

## The design sheet and its linter
Write one row for each tile before building, as a CSV, and run this from the skill's folder.

```
$ python scripts/lint_dashboard.py assets/sample-sheet.csv
Level  Tile                       Finding
ERROR  Impressions                KPI with no comparison.
ERROR  Leads by channel           Pie with 8 parts. Use sorted bars.
ERROR  Spend and leads            Two axes on one chart. Split it in two.
WARN   Cost for each qualified le Nobody is told whether up is good.
WARN   Impressions                Top row number that rarely changes a decision.

Tiles 6, errors 3, warnings 2
```

How to read this run. Impressions leave the top row, the pie of eight becomes sorted bars, spend and leads become two charts on the same dates, and cost gets "down is good". Use `python3` where `python` is not found. The linter cannot tell whether the question is worth asking.

## Ranges, filters and freshness
- Compare like with like. 28 days against the previous 28, so the weekdays match.
- Presets for 7, 28 and 90 days and 12 months, with a comparison switch.
- Filters at the top apply to every tile. Show which are active.
- State the data's age on the screen. "Data to 7 December. Search data arrives about two days late."
- Mark tracking changes, releases and campaigns on the trend line.

## Tool notes
- Point the dashboard at a small summary table, not at raw events. It loads faster and avoids connector limits. Google renamed Looker Studio to Data Studio in April 2026, so its help pages now use that name.
- Blending sources inside the dashboard tool is fragile. Join the data before it reaches the tool where possible.
- One dashboard with a filter for each client or site beats a copy for each.

**If it is slow, in this order.** Fewer tiles that each query live. A summary table. Extracted or cached data. Shorter default range. Blends moved out of the tool.

## Places a careless build misses
- A tile with its own fixed dates that ignores the range at the top.
- "This month" on the 3rd compared with the whole of last month.
- Rates averaged across rows in the total line of a table.
- Totals of people added over days. The same person is counted each day.
- A filter that one source lacks, so half the tiles ignore it.
- An axis that starts high and makes a ripple look like a cliff.
- "Other" larger than any named slice.
- Two shades that look alike when printed or on a projector.
- A credential tied to a person. The tiles go blank when they leave.
- Currency and time zone that differ between sources.
- An empty day that shows as zero.

## Judge the dashboard
Say in words which lines hold. A number that fails its check against the source stops the launch. So does a missing question. Fix the rest by what would mislead a reader most.

| Part | Holds when |
|---|---|
| Question | One, on the screen, with a reader and an action |
| Right numbers | Three proven, definitions shown, record used |
| Top row | All pass the five tests, each compared |
| Charts | Each fits its question, honest axes |
| Reading | Ten second test passed, order runs general to detail |
| Colour and access | One meaning for each, nothing by colour alone, readable contrast |
| Upkeep | Freshness shown, owner named, access through a shared account |

## Checklist before it ships
The short list. For a review, or a dashboard that steers money, run every line of `references/review-checks.md`.
- The type is chosen and the question is written on the screen
- It fits one screen at the size people will use
- Each KPI tile has a name, value, period, comparison, good direction and definition
- Each chart matches its question, bars start at zero and no chart has two vertical axes
- Colours mean one thing each and nothing depends on colour alone
- Labels sit on the data and titles say what the chart shows
- The date range, the comparison and the data's age are visible
- Empty and error states say what is missing, tile by tile
- An export carries the title, range, filters and the time it was made
- Someone who has never seen it can say what it shows in ten seconds

## Fix order for an existing one
- **Quick.** Question as subtitle, comparisons on tiles, sort bars, state freshness, hide vanity tiles from the top.
- **Small.** Replace pies and dual axes, fix rates in totals, one colour for each channel.
- **Medium.** Definitions agreed, broken filters, split into two dashboards.
- **Large.** Summary table, single record for each number, alerts.
- **Needs approval.** Removing tiles, changing formulas, wider sharing.

## Illustration, one shop, two screens
Take a made up beauty chain with shops and an online store. All of this is an example.
- **Online manager, each morning.** Is anything broken since yesterday. Orders against the usual range, payment success, phone conversion rate, pages with errors. No month to date.
- **Marketing head, each Monday.** Which channel gets more. New customers and cost by channel, four weeks against the four before. No live numbers.
- Both asked for "the ecommerce dashboard". One screen for both would serve neither.

## Confirm with the owner, only when it changes the work
- **What do you do after looking.** Recommend not building until there is an answer.
- **Which number is right when two differ.** Recommend the store or CRM.
- **May unused tiles be archived.** Recommend yes, kept for a month.

## Rules that matter
- A number with no comparison is decoration.
- If people need to explore, link to a report. Do not add tiles.
- The same chart type for the same kind of question. Variety for its own sake slows reading.
- Do not put vanity numbers in the top row. Top row numbers must change a decision.
- A dashboard nobody opens is cut, not redesigned.

## Output format
Tile sheet, checklist and actions are tables. A review is written as short bullets, each naming the tile.
1. **Reader, question, type** in three lines.
2. **Sketch** with real tile names.
3. **Tile sheet.** Name, kind, definition, source, comparison, good direction, question.
4. **Linter output** and changes made.
5. **Ranges, filters, freshness, alerts.**
6. **Data needed.** Source, grain, owner, exists or not.
7. **For a review.** Findings, worst first. Check id, tile, what a reader would wrongly conclude, fix. Wrong numbers come before looks.
8. **Actions.** Number, action, who, effort, effect.
9. **What does not hold, checklist, still open.**

When a source is missing, print it. `skipped: CRM access, not given. Qualified leads tile designed, number not proven.`

## Done means
The linter shows no error, three numbers match their source, a stranger read it in ten seconds, freshness and owner are on the screen, and a review date is set.

## Related skills
- Definitions are missing. `measurement-plan`, first.
- Two sources for one number. `data-reconciliation`.
- The feed. `ga4-bigquery`, with the tile sheet as the list of columns.
- The words beside it. `analytics-reporting`.
- A tile moved and nobody knows why. `traffic-drop-analysis`.

## Limits
This skill returns a design and a review, not a built dashboard. Say which data sources were confirmed and which were assumed. Colour choices need a check in the real tool, in light and dark themes, because contrast changes with the background.
