---
name: ai-traffic-tracking
description: Measure visits from AI assistants such as ChatGPT, Perplexity, Gemini, Copilot and Claude in GA4, with a custom channel group and regex, a report of which pages they land on and whether those visits convert, and an honest account of the AI traffic that analytics cannot see. Use when asked how to track ChatGPT or AI traffic in GA4, AI referral traffic, LLM traffic, traffic from AI search or AI Overviews, whether Perplexity or Gemini sends visitors, how to build an AI channel group, or whether AI visitors convert better than search visitors.
metadata:
  version: 1.1.0
---

# AI traffic tracking

Part of the traffic from AI assistants is easy to see, part is hidden in Direct and part is counted as ordinary Google search. This skill measures the part that can be measured, shows which pages earn it and says plainly what stays invisible.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **Count what is counted, describe the rest.** The hidden part gets words, never an estimate.
- **Ask first**
  - Saving a new channel group in a shared property.
  - Changing the default grouping used in reports to the new one.
  - Adding a survey option to a live form.
- **Never**
  - Report a growth percent on a base under about 100 sessions.
  - Say AI visitors convert better unless the ranges are apart.
  - Call crawler hits visits, or visits mentions.
  - Give a market share or growth figure for an assistant without a named, dated source.
- **Where facts come from.** Session source in GA4, then the raw export, Search Console for Google's own surfaces, server logs for fetches, customer answers for the unclicked. GA4's own AI channel and your rule will differ. Report your rule and show the other beside it.

## 0. Start
1. The property and the period to look at. At least 90 days, because the numbers are small.
2. The question behind the request. Is AI sending visitors, which pages, do they convert, is it growing.
3. Whether the property's default channel group already shows an AI assistant channel.
4. Access to change channel groups, or read only.

| Question behind it | Do |
|---|---|
| Can we see it at all | Rule, table by source, the three kinds. Half an hour |
| Is it worth work | Table with ranges, landing pages, share of key events |
| Which pages earn it | Landing page read, step 5 |
| Why did it fall | Same steps as any channel, `traffic-drop-analysis`, but with counts first |
| Are we named in answers | Not a GA4 question. Say so and stop |

**Size decides what may be said.**

| Assistant sessions in the period | Say |
|---|---|
| Under 100 | Count and landing pages. No rates, no trends |
| 100 to 1,000 | Rates with their range. Trends by quarter |
| Over 1,000 | Rates by assistant, trends by month |

## The three kinds of AI traffic
| Kind | Example | Where it shows in GA4 |
|---|---|---|
| Visible referrals | A click on a source link inside an assistant's answer in a browser | A referral, or the AI assistant channel, with the assistant as source |
| Hidden visits | A link opened from an assistant's phone app, or copied and pasted | Direct, with no source at all |
| AI answers inside search | Google AI Overviews and AI Mode | Organic Search, mixed with ordinary Google clicks |

Only the first kind can be counted in GA4 sessions. Google shows the third in its own report, clicks and impressions from AI Overviews and AI Mode, in Search Console and in GA4 once the two are linked. It is search data, not sessions, and GA4 holds it from 18 May 2026. Say what is not counted in every report.

## The method
1. **Export session source** with sessions, engaged sessions and key events for at least 90 days.
2. **Run the script.** It groups the sources, shows ranges and lists names that look like assistants and are not on the list.
3. **Read the leftovers by hand.** Scan referral sources with more than a few visits. New assistants appear there first.
4. **Build the channel group** with the rule below, placed above Referral.
5. **Read the landing pages.** The top ten, or all when there are fewer, each opened and read, with the four notes from the reference.
6. **Compare quality** against Organic Search on the same landing pages, not site wide. Assistants send people to guides, search sends them everywhere.
7. **Read Search Console** for Google's AI surfaces, on its own line.
8. **Look at Direct on deep pages** as a clue.
9. **Write what is not in the count.**
10. **Set the next look.** Monthly for the table, quarterly for the rule.

## The channel rule
Channel name AI assistants. Condition, source matches regex.

```
.*(chatgpt|openai|perplexity|gemini\.google|copilot\.microsoft|claude\.ai|deepseek|meta\.ai|grok\.com|mistral\.ai|phind|you\.com|poe\.com).*
```

Add a second condition joined with OR, medium exactly matches `ai-assistant`, so the sessions GA4 already recognises are kept. A custom channel group applies to past data as well, so the history fills in once it is saved. A standard property can hold two custom channel groups beside the default. Review the list every quarter. New assistants appear and old ones change domains.

Checks on the rule.
- [ ] No partner, customer or page of your own matches it. `poe.com` and `you.com` can match the end of longer names, so read the matches.
- [ ] Google and Bing organic did not move.
- [ ] Links you tagged yourself for an AI placement also land here, or are kept apart on purpose.
- [ ] A date is written beside the rule.

The full list is in `references/checks.md`, 68 checks with fault and fix on the rule, sources, numbers, landing pages, search surfaces, hidden visits and logs. It also holds a same page comparison and replies to common questions. Building steps and side evidence are in `references/reports.md`.

## The script
Run it from the skill's folder.

```
$ python scripts/ai_sources.py assets/sample-sources.csv
Source            Sessions  Key events    Rate  Likely range
ChatGPT                412          21    5.1%  3.4% to 7.7%
Perplexity              96           6    6.2%  2.9% to 13.0%
Gemini                  58           2    3.4%  1.0% to 11.7%
Copilot                 37           1    2.7%  0.5% to 13.8%

All assistants         603          30    5.0%  3.5% to 7.0%
Search engines      48,210       1,205    2.5%  2.4% to 2.6%

Reading   The two ranges do not overlap, so the gap is probably real.
Share     1.21% of all sessions in the file
Check     new-ai.example.net, 14 sessions, looks like an assistant and is not on the list
```

How to read this run. One name on the list is new and needs a look. Assistants convert at about twice the rate of search and the ranges do not touch, so the gap is probably real for this site and period. It still says nothing on why. Step 6 may remove it. Copilot had one key event, which is no rate at all. Use `python3` where `python` is not found, and `--regex` to print the rule.

## Reading the result
| What you see | What it means |
|---|---|
| A few dozen sessions a month | Normal for most sites. Report the count, not a percent change |
| AI visits land on guides, comparisons and data pages | Those pages are being cited. They show what to write more of |
| High engagement, few key events | Visitors arrive informed and late in their research, often on pages with no next step. Add one |
| Direct visits to deep pages rise in step with AI referrals | A sign of hidden AI visits. A sign, not a count |
| The built in channel shows less than your own group | Compare the source lists. Google decides which assistants it recognises, and its channel began in May 2026 |

## What to do with a cited page
| Finding | Do |
|---|---|
| No next step | Add one that fits the question, high on the page |
| Facts out of date | Correct them first. The page is being repeated elsewhere |
| Lands on a thin or old page | Improve it, or point it to the better one |
| Lands on a page that no longer exists | Redirect. Assistants also link to addresses that never existed, so watch the 404 report |
| Lands on documentation or a PDF | Make sure it carries the tag and a way back to the site |
| One comparison page takes most visits | Keep it right, then write its neighbour |

## Places a careless look misses
- Visits already tagged by the assistant itself with its own campaign source, which can sit in Unassigned or a campaign row. OpenAI's publisher help says ChatGPT adds `utm_source=chatgpt.com` to its links.
- Search inside an assistant that opens in an app's own browser.
- The 404 page as a landing page.
- The same assistant under two addresses, old and new.
- `bing` as source for people who used its chat.
- Staff testing prompts. Check the internal filter.
- A consent banner on the landing page, which hides those who decline. Assistants' visitors are no different.

## Worked example
A made up software review site, 90 days.

| Source | Sessions | Engaged | Key events | Key event rate |
|---|---|---|---|---|
| chatgpt.com | 412 | 318 | 21 | 5.1% |
| perplexity.ai | 96 | 71 | 6 | 6.3% |
| gemini.google.com | 58 | 40 | 2 | 3.4% |
| copilot.microsoft.com | 37 | 22 | 1 | 2.7% |
| AI assistants in total | 603 | 451 | 30 | 5.0% |
| Organic Search for comparison | 48,210 | 29,890 | 1,205 | 2.5% |

The reading given. AI assistants sent 1.2 percent as many sessions as search. Their key event rate looks twice as high and the ranges are apart, but it rests on 30 key events and on different landing pages, so it is likely and not settled. Four comparison pages took 61 percent of the AI landings. Recommendation, add a clear next step to those four pages and look again in 90 days.

## Judge the report
Say in words which lines hold. The report waits while the rule or the scope does not. A gap in the others is named in it.

| Part | Holds when |
|---|---|
| Rule | Saved above Referral, checked, dated |
| Honest scope | The three kinds named, no estimate, no crawler counted |
| Numbers | Counts beside rates, ranges shown |
| Pages | The top ones read, four notes each |
| Next | One action for each finding, next date |

## Illustration, a recipe site
A made up recipe site publishes dishes that people ask about in plain words.
- An answer that gives the whole recipe needs no click. Falling visits can go with rising use, and GA4 cannot show it.
- The visits that do come are likely to be for a photo, reviews or a scaled list. Those are the next steps to offer.
- The figure to watch is what those visitors do, beside how many there are.

## Confirm with the owner, only when it changes the work
- **May a channel group be added.** Recommend yes. It alters no data.
- **What would you do if the number were high.** Without an answer, recommend the half hour version.

## Rules that matter
- Small numbers first. A rise from 20 to 60 is 40 visits, not 200 percent growth.
- AI crawlers fetching pages are not visits. GA4 does not see them. Server logs do.
- Do not claim AI Overviews traffic from GA4. It cannot be separated there.
- Never add Search Console's generative AI clicks to its normal clicks. They are already inside.
- Do not tag links to control this. You cannot tag a link an assistant writes.

## Output format
Source table, landing pages and actions are tables. Findings are short bullets.
1. **Answer.** How many, which pages, does it matter yet.
2. **Scope.** The three kinds, period, what is missing.
3. **Rule** and where it was put.
4. **Source table** with ranges.
5. **Landing pages.** Page, sessions, type, what is quotable, next step, still right.
6. **Against search**, same pages.
7. **Search Console and Direct**, apart and labelled as clues.
8. **Actions.** Number, page, action, who, effort, what to watch.
9. **Next look and still open.**

When a source is missing, print it. `skipped: server logs, no access. Fetches by assistants not reported.`

## Done means
The rule is saved and checked, the report has counts with ranges, the top landing pages were read, the invisible part is named in words, and a date is set.

## Related skills
- The channel group. `ga4-setup`.
- Exact counts. `ga4-bigquery` has the query.
- The monthly page. `analytics-reporting`, with the source table.
- Placements you can tag. `utm-tracking`.

## Limits
The list of assistants changes fast and the regex is a starting list, not a complete one. The behaviour of the built in channel and of the Search Console report is as described by Google in late 2026. Say which period was read and that hidden visits and AI answers inside search are not in the count.
