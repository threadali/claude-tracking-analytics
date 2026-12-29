---
name: traffic-drop-analysis
description: Diagnose a sudden drop or spike in traffic, leads or sales by first separating a real change from a tracking fault, then finding which channel, page, device or country explains it, matching the pattern to its likely cause and saying how sure the answer is, with a script that ranks segments by their share of the change. Use when asked why traffic dropped, why organic traffic, conversions, leads or revenue fell or spiked, whether a drop is real or a tracking problem, what happened on a given date in GA4, whether a Google update or a cookie banner caused a fall, or to investigate any anomaly in analytics. Use it whenever before and after numbers are shared, even when the sums look easy to do by hand, because it runs the breakdown script and tests whether every segment moved together.
metadata:
  version: 1.1.0
---

# Traffic drop analysis

When a number falls, the first answer people reach for is usually wrong. This skill works in a fixed order. Is it real, where exactly is it, what pattern does it match, how sure are we. It ends with one cause and its evidence, or an honest shortlist.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **Diagnose before prescribing.** No page is rewritten, no budget moved and no tag changed on the strength of this analysis alone.
- **Ask first**
  - Sending a test form or order.
  - Rolling back a release or a container version.
  - Telling a client or a board a cause that is only likely.
- **Never**
  - Name a search update as the cause without its date and a matching loss in search.
  - Make up a benchmark for what similar sites lost.
  - Leave out a number that points the other way.
- **Where facts come from.** The backend for real sales or leads, Search Console for Google search, the ad account for paid, the sending tool for email, GA4 for the split, the release log for dates. When GA4 and a source's own tool disagree on direction, trust the source's own tool for its channel and treat GA4 as the suspect.

## 0. Start
1. The number that moved, by how much and from which date.
2. Compared with what. The weeks before, the same days last year, a target.
3. What changed around that date. A release, a banner, a campaign ending, a price change, a holiday.
4. What can be read. GA4, Search Console, ad accounts, backend orders or leads.

If line 3 is empty, ask for the release log, container versions, banner changes, campaign calendar, price and stock changes, and host or domain changes. "Nothing changed" is an answer to test, not a fact.

**What moved decides the first look.**

| Moved | Not moved | Start at |
|---|---|---|
| Sessions | Leads and sales | Quality of what was lost. Often bots, consent or low intent pages |
| Sessions and sales | Rate | Real loss of demand or visibility. Step 3 |
| Sales or leads | Sessions | The funnel, the form or the offer |
| GA4 everything | Backend | Measurement. Step 2 decides |
| Key events only, to near zero | Sessions | One broken event. `tracking-debugging` |
| Revenue | Orders | Basket size, mix, currency or value field |

**What was supplied decides the depth.** Two totals only gives the size and the list of what to export. Totals by segment runs the script. Access or exports by page and day runs everything.

## 1. Size it
- Whole weeks against whole weeks. At least two, ideally four on each side.
- Same weekdays last year. A fall of 12 percent that also happened last year at 11 is a season with one point to explain.
- Daily chart over 13 months. Is the new level outside the usual range of a week, or was the last period unusually high.
- Leave out the last two or three days.
- Name the first bad day, and the hour if hourly data exists.
- Count beside every percent.

**Is it worth chasing.** Look at the last eight or more comparable weeks. A week inside their normal highs and lows is noise. Say so and stop.

## 2. Is it real
| Check | If yes |
|---|---|
| Backend orders or leads fell by a similar share | It is real. Look for a marketing or site cause |
| Backend is steady while GA4 fell | Measurement. Go to `tracking-debugging` |
| A banner, tag or site release went live on the first day of the drop | Measurement until proven otherwise |
| Every channel fell by about the same percent | Measurement, an outage or a holiday. One channel rarely drags the others |
| Search Console clicks are steady while GA4 organic fell | Measurement |
| Engagement or pages for each session changed sharply on the same day | A tag is firing differently. Measurement |

Then five quick proofs, each ticked from something seen.
- [ ] Load the home page in a clean profile. One `page_view` leaves.
- [ ] Press accept, then reject. The tag behaves as before the drop.
- [ ] Open a page of each type, above all the type that fell.
- [ ] Compare page views for each session and engagement rate across the first bad day. A step means the tag changed.
- [ ] Compare by browser. A fall in one browser only is technical.

If measurement, stop here, state which dates are wrong and hand over. Do not go on to explain a fall that did not happen.

## 3. Read the shape
| Shape | Points to | First question |
|---|---|---|
| Cliff in one day, stays down | Switched off, blocked, broken, removed | What was released that day |
| Cliff, then partial return | Outage, crawl fault, disapproval since fixed | What was repaired |
| Slope over weeks | Rankings, demand, competition, a tired campaign | Which pages or ads slide |
| Steps down on several dates | Several causes, or a rollout by country or template | What was rolled out in stages |
| Return to an old level | The comparison period was the odd one | What lifted the last period |
| Weekday only fall | Business visitors, a holiday, office filter | Is the office filter new |
| Spike then gap | A one off post or a bot wave | Which source and page |

## 4. Break it down
Channel first, with the script. Then split the largest mover by landing page, then by device, country and new or returning. Stop when one more split no longer narrows it.

Export sessions, leads or revenue for each segment in the two periods and run this from the skill's folder. Two samples are in `assets`.

```
$ python scripts/change_breakdown.py assets/sample-channels.csv
Total before        34,020
Total after         27,174
Change              -6,846 (-20.1%)

Segment                        Before      After     Change   Percent  Share of change  Note
Organic Search                 18,240     11,310     -6,930    -38.0%             101%  
Direct                          5,310      5,488       +178     +3.4%              -3%  moved the other way
AI assistants                      61        143        +82   +134.4%              -1%  small base, read the count not the percent, moved the other way
Paid Search                     6,120      6,045        -75     -1.2%               1%  
Organic Social                  1,265      1,190        -75     -5.9%               1%  
Email                           2,140      2,096        -44     -2.1%               1%  
Referral                          884        902        +18     +2.0%               0%  moved the other way

Largest mover       Organic Search is 97% of the gross drop
Top two movers      Organic Search and Paid Search are 98% of the gross drop
Reading             Concentrated. Start with Organic Search and split it again by page, device or campaign.
```

Use `python3` where `python` is not found. When every sizeable segment falls by about the same percent, the script says so and points at tracking, consent, season or a site wide cause. Try `assets/sample-even-drop.csv` to see that reading.

When the numbers were pasted into the chat, type them in and skip the file. Write each number without commas.

```
python scripts/change_breakdown.py --rows "Organic Search=18240,11310" "Paid Search=6120,6045" "Direct=5310,5488"
```

Checks on the reading.
- Look at gross movement too. Two large opposite moves can hide in a small net change.
- If Direct rose by about what another channel lost, visits were relabelled, not lost.
- If a mover explains under half the change, keep splitting. There is a second cause.
- Channel names may have changed. A new channel in the group moves visits out of an old one with no change on the ground.
- For a rate, separate the mix from the rate. Rate at the old mix, then the mix at the old rate.

## 5. Investigate the channel
Follow the block for that channel in `references/investigations.md`. It gives the reads in order and what each result means, for organic, paid, direct, email, referral, social, a conversion only fall, spikes and season.

Then work through the lines for that channel in `references/checks.md`. It holds 75 checks with fault and fix, what to run first by type of site, and the pairs of causes that are easy to mix up.

## Patterns and likely causes
| Pattern | Likely causes | Confirm with |
|---|---|---|
| Organic Search down, a handful of pages | Those pages lost rankings, were changed, redirected or removed | Search Console by page, position and clicks |
| Organic Search down, whole site, on one date | A search engine update, an indexing or robots fault, a migration | Search Console coverage and the dates of known updates |
| Organic impressions steady, clicks down | Search results changed above your listing, such as an AI answer or a new feature | Search Console click rate by query |
| Organic impressions down, position steady | Fewer people searching. Season or fading demand | Last year's curve and a trends tool |
| Paid down on one date | Budget ran out, a card failed, ads disapproved, a campaign ended | The ad account's change history |
| Direct up while another channel is down | Source information is being lost. Redirects, a missing tag, an app opening links | Landing pages in Direct |
| Email down | Fewer sends, a deliverability problem, a broken link | The send log |
| Referral down | One referring site removed or changed a link | Referral by source |
| Everything down by a similar share | Tracking, a banner, an outage, a public holiday | The backend and the release log |
| One country or city spikes with no engagement | Bots | Hostname, pages hit, engagement time |

## 6. Prove it
A cause has to pass four tests.
1. **Date.** It happened on or just before the first bad day.
2. **Place.** It touches the segment that fell and not those that held.
3. **Size.** It could plausibly take that many visits.
4. **Second source.** Something independent shows it too.

Then try to break it. What would also be true if this cause were wrong. Name the next best explanation and why it loses.

## Confidence
| Level | Standard |
|---|---|
| Confirmed | Two independent sources agree and the timing fits to the day |
| Likely | One source and the timing fit, and no other change explains it |
| Possible | The pattern fits but timing or a second source is missing |
| Unknown | Nothing fits. List what was ruled out |

All four tests is confirmed or likely, depending on the second source. Three is possible. Fewer is unknown.

## Places a careless look misses
- A banner update that changed the default for one region only.
- A redesign that kept the pages and dropped their internal links.
- A `noindex` or a blocked folder carried over from staging.
- A redirect that works and strips the campaign tags.
- An ad account paused by a failed card on a weekend.
- A partner that ended a listing.
- A page moved out of the menu.
- A product out of stock. The page ranks, the visit comes, nobody buys.
- A tracking fix. Doubled views were repaired, so the honest number looks like a fall.
- Last year's comparison holding a one off, such as press coverage.
- A new internal filter that removed a call centre.

## Judge the diagnosis
Act on it when size, real or not, place and cause all hold. If one does not, name it, call the cause possible at most and give the next check. A form, page or tag seen broken is repaired without waiting for the rest.

| Part | Holds when |
|---|---|
| Size | Whole weeks, last year, noise ruled out |
| Real or not | Backend read and five proofs done |
| Place | Segment explains most of it, second split done |
| Cause | Four tests passed |
| Honesty | Runner up named, unchecked sources listed |

## What to do next
| Finding | Act now | Do not yet |
|---|---|---|
| Measurement | Fix, annotate, restate dates | Report the fall as lost business |
| Technical search fault | Undo it, request a recheck of key pages | Rewrite content |
| Rankings lost on a few pages | Find the cause first. Lost links, a technical change, a better page above. Improve a page only where it answers worse than what now ranks | Rewrite pages that still answer well |
| Search update, many pages | List what fell and held, look for the shared trait | React within the rollout |
| Fewer searches | Plan for the season, grow other topics | Call it a failure |
| Paid stopped | Restore, check alerts | Raise bids to catch up |
| Conversion fault | Fix the form or step the same day | Buy more traffic |
| Unknown | The next two checks with an owner | Guess in writing |

The order of recovery, how long to wait for each kind and wording for the client are at the end of `references/checks.md`.

## Illustration, a season that looks like a fall
Take a made up music blog that publishes a yearly recap each December, shared widely for three weeks. January against December falls sharply, across search, social and referral at once.
- Every channel falling together suggests tracking. The backend and page check clear it.
- The page split shows recap pages hold nearly all the loss.
- The same weeks last year have the same shape.
- Reading. Season, confirmed by two sources. Compare January with January.

## Confirm with the owner, only when it changes the work
- **What went live in the week before.** Recommend asking the developer, not the marketing team.
- **Real orders or leads for both periods.** It settles step 2 in one line.
- **Is anything already being changed in response.** Recommend holding until the cause is likely.

## Rules that matter
- Never name a cause from one report. Find the second source.
- Compare whole weeks. A period that ends on a Sunday against one that ends on a Wednesday invents a change.
- Percent changes on small numbers mislead. Give the count.
- A search update is a cause only when the date matches and the loss is in search. It is the most over used explanation there is.
- Several small causes are common. If the top mover explains half the drop, keep going.
- Say what you could not check.

## Output format
Findings are short bullets, each with a date, a place and a count. The breakdown and action list are tables.
1. **Answer.** What fell, why, how sure, in two sentences.
2. **Size.** Whole weeks, last year, first bad day.
3. **Real or measurement**, with the proofs.
4. **Breakdown** and the second split.
5. **Cause.** The four tests, with evidence for each.
6. **Runner up** and what was ruled out.
7. **Actions.** Number, action, who, effort, expected effect, date.
8. **Watch.** Which number, what level says it is recovering, when to look.
9. **Not checked.**

For a client, send 1, 2, 7 and 8 only.

When a source is missing, print it. `skipped: Search Console, no access. Organic cause stays possible at most.`

## Done means
The first bad day is named, the backend was read or its absence stated, one segment and page group holds the change, the cause passed its tests or is called unknown, and there is a date to look again.

## Related skills
- Measurement. `tracking-debugging`, or `consent-mode` after a banner.
- Conversions fell, traffic did not. `funnel-analysis`.
- The two tools disagree. `data-reconciliation`.
- Hidden AI visits in Direct. `ai-traffic-tracking`.
- Telling people. `analytics-reporting`, with the answer and the breakdown.

## Limits
Say which sources were read and for which dates. This skill finds where the change is and what it matches. Proving a ranking cause needs search data, and proving a tracking cause needs a look at the site.
