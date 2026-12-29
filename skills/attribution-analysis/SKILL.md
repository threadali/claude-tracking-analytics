---
name: attribution-analysis
description: Work out which marketing channels really drive sales when the tools disagree, by anchoring on real revenue, laying each platform's claim beside GA4 and the backend, reading attribution models and windows, using blended measures such as marketing efficiency ratio, adding what customers say and planning a holdout test for the channel in doubt. Use when asked about marketing attribution, which channel deserves credit, whether Meta or Google ads are really working, why platforms claim more sales than exist, last click against data driven attribution, attribution windows, view through conversions, incrementality, blended ROAS or MER, or where to move budget.
metadata:
  version: 1.1.0
---

# Attribution analysis

Every ad platform marks its own homework, and analytics tools only see clicks. No report tells you what would have happened without a channel. This skill puts the claims side by side, anchors them to real revenue and ends with a budget decision and how sure it is.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **Recommend a step, never move money.** Budget changes and tests are the owner's to approve, each time.
- **Ask first**
  - Pausing or cutting any channel, even for a test.
  - Holding back a region.
  - Changing an attribution model, a window or a primary conversion.
  - Asking customers a new question at checkout.
- **Never**
  - Present a model's credit as the truth.
  - Quote an industry return, or a platform's average, as a target.
  - Fill in missing spend, margin or new customer figures.
  - Drop a channel from the table because it cannot be tracked.
- **Where facts come from.** Backend for sales and new customers, invoices or accounts for spend, each platform for its own claim with its window, GA4 for click shares, customers for what they remember. When two disagree, show both with what each counts. Do not split the difference.

## 0. Start
1. The decision. Which budget might move, from where to where, and by how much.
2. Spend by channel for the period, and real revenue and new customers from the backend.
3. What each platform claims, with its attribution window, and what GA4 shows by channel.
4. How long people take to buy and whether sales close on the site or later through a salesperson.

**The business decides how much to trust clicks.**

| Business | Clicks tell you | Lean on |
|---|---|---|
| Store, quick purchase, mostly paid search | A lot | Last click beside blended |
| Store built on social and creators | Little | Blended, new customers, holdout |
| Leads with a long sale | The first visit at best | CRM source, asked source, cohort by lead month |
| Subscription | Sign ups, not worth | Cost against value kept after 90 days |
| Local service | Little, people call | Calls, asked source, area tests |
| Very small, under about 50 sales a month | Too few for any model | Asked source, one change at a time |

**The question decides the tool.**

| Question | Tool |
|---|---|
| Is marketing as a whole paying | Blended measures against break even |
| Which ad or audience inside a platform | That platform's report |
| Which channel starts, which closes | Path table |
| Would we lose sales without this channel | Holdout |
| Where does the next 1,000 go | Marginal cost, from the last change in spend |

## 1. Check the inputs
Do not analyse until these are ticked or their absence is written down.
- [ ] Tracking passed `conversion-tracking`. One primary for each outcome.
- [ ] Same period and time zone for all rows.
- [ ] Spend includes agency fees and creative, or says it does not.
- [ ] New and returning customers are split in the backend.
- [ ] Refunds are treated the same in revenue and in claims.
- [ ] Each window is read from the account today. Click days, view days.
- [ ] The period is at least one buying cycle long and ended one cycle ago.
- [ ] Sales, stock gaps, press and price changes in the period are listed.

The full list is in `references/checks.md`, 71 checks with fault and fix on the question, anchor, spend, claims, paths, each channel, customer answers and the step. It also holds how to read sources that disagree, tests from cheap to dear and wording for the owner.

## 2. The scoreboard
Numbers no platform can bend. Run the script from the skill's folder.

```
$ python scripts/attribution.py claims --orders 500 --revenue 60000 --new 380 --margin 55 --rows "Meta=9000,310,95" "Google Ads=6000,280,205"
Platform           Spend  Claimed  Last click  Cost, claimed  Cost, last click
Meta               9,000      310          95          29.03             94.74
Google Ads         6,000      280         205          21.43             29.27

Real orders          500, average value 120.00
Claims added up      590, 118% of real orders
Revenue over spend   4.00
Spend for each new customer  39.47
Break even revenue over spend at 55% margin  1.82
Reading              The claims cannot all be true. At least 90 claims have no order of their own.
```

Read it in this order.
1. **Revenue over spend against break even.** Break even is 1 divided by gross margin. Below it, growth on the first order loses money, which can be right only if repeat orders are proven.
2. **Spend for each new customer** against what a customer is worth in the first months, from the backend.
3. **Claims against real orders.** Over 100 percent proves double claims. Under 100 proves nothing.
4. **The spread between claimed and last click cost.** The wider it is, the more the channel's worth is an open question.

Use `python3` where `python` is not found.

## 3. The path table
Export conversion paths, or build them with `ga4-bigquery`, and compare four simple models.

```
$ python scripts/attribution.py paths assets/sample-paths.csv
Channel                First      Last    Linear  Position   In path  Role
Organic Search         112.0      70.0     111.0     103.0       46%  starts
Paid Search             55.0     145.0     100.0     100.0       39%  closes
Paid Social            138.0       0.0      59.0      63.0       37%  starts
Direct                  40.0      70.0      55.0      55.0       19%  closes
Email                   25.0      85.0      45.0      49.0       23%  closes

Conversions 370, with one touch only 51%
Paths hold clicks only. No model here shows what would have happened without a channel.
```

How to read this run. Paid Social starts 138 journeys and closes none, so last click would call it worthless. Email mostly closes. Neither line says what would have happened without them. A channel that "starts" is a candidate for a holdout, not a winner.

- A channel in many paths and rarely alone is a helper. Judge it with the channels it feeds.
- If most conversions have one touch, models will agree and the paths add little.
- Short windows and rejected cookies cut paths. Direct at the end often hides an earlier channel.

## What each source is good for
| Source | Trust it for | Do not trust it for |
|---|---|---|
| The backend or CRM | How much was sold and to whom | Where the buyer came from |
| GA4 | The share of click paths across channels, on one set of rules | Views without clicks, other devices, people who declined cookies |
| An ad platform's report | Comparing ads, audiences and creatives inside that platform | Its total, and any comparison with another platform |
| Customer answers | Channels that leave no click, such as podcasts and word of mouth | Precision. People remember the last thing |
| A holdout test | What a channel truly adds | Anything outside the tested period and place |

## Models and windows
| Model | How it gives credit | Tends to favour |
|---|---|---|
| Last click | All to the final click before the sale | Branded search, retargeting, email |
| Data driven | Shared across clicks by their modelled effect | Whoever has the most data. Hard to check |
| Platform reporting | To the platform, for clicks and often for views inside its window | The platform |

Windows decide a great deal. A platform that counts a sale for seven days after a click and one day after a view will claim sales that analytics gives to another channel. Write each platform's current window beside its number, and read it from the account, not from memory.

## 4. Read each channel
For every channel write five lines. No line may be skipped, "not known" is allowed.
1. **Job.** Creates demand, catches demand, or brings people back.
2. **Claim.** Its own number and window. Click and view apart.
3. **Clicks.** Its last click and first click share.
4. **People.** How often customers name it.
5. **Movement.** What happened to total new customers the last time its spend changed by a fifth or more.

| Pattern across the five | Reading | Step |
|---|---|---|
| All point up | Working | Raise by a step |
| Claim high, movement flat | Taking credit | Holdout |
| Claim low, people name it often | Under credited | Protect, test up |
| Closes much, starts little, mostly brand terms | Catching demand | Cap it, measure brand demand |
| Few of anything | Too small to read | Give it a fair budget for one cycle or stop |

## Signs to read
| What you see | What it suggests |
|---|---|
| Platform results rise while total sales stay flat | The platform is claiming sales that would have happened anyway |
| Branded search has the best return in the account | It is catching demand made elsewhere. Do not scale it as if it created the demand |
| Retargeting looks far better than prospecting | Same reason. Check with a holdout |
| A channel has many view through conversions and few click ones | Weak evidence. Report click and view numbers apart |
| Pausing a channel changes nothing in total sales | It was not adding much. The cheapest test there is |
| Customers name a channel that analytics never shows | It works without clicks. Protect its budget from last click thinking |

## 5. Ask customers well
- One question after the order or on the form. "How did you first hear about us." First, not last.
- A short list in changing order, plus a free text "other".
- Read the free text by hand each month. It holds the names of shows, people and groups.
- Compare shares, not counts, and only among those who answered.
- Expect "search" and "social" to be over named. People recall the place, not the ad.

## 6. The next unit of spend
Average return hides the last pound spent. Take two periods with different spend and nothing else changed.
- Added new customers divided into added spend is the marginal cost.
- An illustrative sum. Spend from 6,000 to 8,000 and customers from 150 to 175 is 2,000 for 25, so 80 each, while the average still reads 46.
- Move money toward the lower marginal cost, not the lower average.
- One pair of periods is a hint. Season and offers move it too.

## 7. Test the channel in doubt
Design, length, noise check, sums and what to do when a test is not possible are in `references/holdout-tests.md`. Write the decision rule before it starts.

## 8. Decide
| Evidence | Largest step now |
|---|---|
| Holdout read outside the noise | Up to a half |
| Two independent sources agree | About a fifth |
| One source only | A tenth, or a test |
| Sources conflict | None, test |

Hold for one buying cycle. Watch blended measures and new customers. Then decide again.

## Places a careless reading misses
- Brand searches inside "Google Ads", which lift its average.
- An automated campaign that mixes brand, retargeting and prospecting in one number.
- Existing customers counted as wins by retargeting.
- Coupon and cashback sites that join at the checkout.
- A price cut or press piece in the same weeks.
- Email credited for sales an ad started.
- App and shop sales that no click shows.
- Agency reports with the window in small print.
- Last days of the period, still filling in.
- Leads priced the same although one source closes far more.

## Worked example
A made up skincare store, one month. Spend was 9,000 on Meta and 6,000 on Google Ads. The store took 500 orders worth 60,000 from 380 new customers.

| Source | Orders claimed | Notes |
|---|---|---|
| Store | 500 | The anchor |
| Meta | 310 | Seven day click and one day view |
| Google Ads | 280 | 120 of them from searches for the brand name |
| Platforms added up | 590 | 118 percent of real orders |

| GA4 channel, last click | Orders |
|---|---|
| Paid Search | 205 |
| Paid Social | 95 |
| Organic Search | 95 |
| Direct | 70 |
| Email | 35 |

The reading given. Revenue divided by all ad spend is 4.0, and each new customer cost 39.47 in ads. Those two numbers are the scoreboard. Meta claims 310 orders and last click gives it 95. The truth sits between, because Meta creates demand that later arrives through search and direct. Google's 280 includes 120 brand searches from people who already knew the store. The decision asked was whether to move 3,000 from Meta to Google. Answer, not on this evidence. Hold Meta back in one region for three weeks and watch total orders there. If orders hold, Meta is over credited and the money moves. If they fall, the platform numbers were closer to right than last click.

## Judge the conclusion
Say in words which lines hold. Without the anchor or a clean signal give no budget advice, only the next test. With both, the table in step 8 sets the size of the step.

| Part | Holds when |
|---|---|
| Anchor | Backend orders, revenue, new customers, true spend |
| Clean signal | Inputs list ticked |
| Several views | Claims, clicks, people and movement all read |
| Cause | A holdout or a clear past change supports it |
| Plain about doubt | Confidence and runner up stated |

## Illustration, a drink with no click
A made up drinks brand puts its name on sports events. Almost none of that ends in a click, and most cans are sold in shops.
- Last click would credit nothing to it. That is a limit of clicks, not a finding about the events.
- The usable evidence is sales by region around events, and what people say.
- The lesson for a small brand. Before cutting a channel with no clicks, ask what else would show its effect.

## Confirm with the owner, only when it changes the work
- **Growth or profit on the first order.** It sets break even. Recommend first order profit unless repeat orders are proven.
- **Gross margin.** No default. Without it, give no verdict on paying.
- **Will you hold back a region for three weeks.** Recommend yes for the largest doubtful channel.

## Rules that matter
- Never add platform numbers together and never compare one platform's claim with another's.
- Judge the whole by the blended measures and the parts by tests.
- Do not change the attribution model to get a better looking report.
- Long buying cycles need long windows. A two week read on a three month sale is noise.
- One month is thin. Say so, and widen the period before a large move.
- State the confidence of every conclusion. Tested, supported by two sources, or one source only.

## Output format
Claims, paths and actions are tables. Channel readings are five short bullets each.
1. **Answer.** The step and how sure, in two sentences.
2. **Scoreboard** with break even.
3. **Claims table** with windows.
4. **Path table**, if there were paths.
5. **Channels**, largest spend first.
6. **Test plan** with its decision rule.
7. **Actions.** Number, step, amount, who, start, review date, what would reverse it.
8. **What does not hold, inputs that were missing, still open.**

When a source is missing, print it. `skipped: customer answers, never asked. Channels with no clicks cannot be judged.`

## Done means
The anchor is from the backend, every channel with spend has five lines, the step matches the evidence table, and a review date and a reversal rule are written.

## Related skills
- Inputs fail. `conversion-tracking`, `utm-tracking`, `data-reconciliation`.
- Paths from raw data. `ga4-bigquery`.
- The rate is the problem, not the channel. `funnel-analysis`.
- Tell the board. `analytics-reporting`, with the scoreboard and the step.

## Limits
Say which numbers were supplied and which windows were confirmed in the accounts. This method does not build a media mix model, which needs years of spend data and suits large budgets. A holdout test needs enough sales in the held back region to read. With too few, say the test cannot answer.
