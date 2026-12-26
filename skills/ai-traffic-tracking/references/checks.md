# AI traffic checks

The numbers here are small, so most mistakes come from reading too much into them or from missing where visits hide. Record each id as `pass`, `fail`, `na` or `unchecked`, with the source name, the page or the row seen.

## Contents
Question Q1 to Q5. The rule R1 to R10. Sources S1 to S8. Numbers N1 to N9. Landing pages L1 to L10. Search surfaces G1 to G6. Hidden visits H1 to H7. Server logs F1 to F6. Report W1 to W7. By site. Finding a new assistant. Reading a change. Same page comparison, worked. Fix methods. Keeping it current. Replies to common questions.

## Question
- [ ] **Q1. What will be done with the answer is known.** Fault, "to have it in the report". Fix, one line in the monthly report and no more.
- [ ] **Q2. Visits and mentions are not mixed.** Fault, "are we visible in ChatGPT" answered with sessions. Fix, say that GA4 counts clicks, and that mentions need a check of answers.
- [ ] **Q3. The period is long enough.** Ideally 90 days or more. Fault, one week. Fix, widen it.
- [ ] **Q4. The consent and tag state is known.** Fault, a banner went live inside the period. Fix, split at that date.
- [ ] **Q5. Someone can edit channel groups, or an exploration is used.** Fault, waiting for access. Fix, an exploration with the same rule.

## The rule
- [ ] **R1. It reads session source.** Fault, page referrer or first user source, so counts differ from every other report. Fix, session source.
- [ ] **R2. It is a custom group, the default untouched.** Fault, a report's history changed for everyone. Fix, a copy.
- [ ] **R3. It stands above Referral.** Fault, below, so it stays empty. Fix, drag it up.
- [ ] **R4. The medium line is joined with OR.** Fault, AND, which leaves almost nothing. Fix, OR.
- [ ] **R5. Dots are escaped.** Fault, `you.com` also matches `youXcom`. Fix, `you\.com`.
- [ ] **R6. Short names are anchored if they catch others.** Fault, a shop whose name ends in `poe.com`. Fix, `(.*\.)?poe\.com` as its own condition, matched on the whole source.
- [ ] **R7. A search engine is not caught.** Compare Organic Search before and after. Fault, it fell. Fix, narrow the pattern for that company.
- [ ] **R8. The whole list was matched against 90 days of sources.** Read each source it catches. Fault, a partner's site. Fix, exclude.
- [ ] **R9. Old and new addresses of one assistant are both in.** Fault, a drop on the day the address changed. Fix, both, reported under one name.
- [ ] **R10. Date, author and next review are noted.** Fault, nobody knows how old the list is. Fix, in the group's description or the report's notes.

## Sources
- [ ] **S1. Referral rows down to five visits were read.** Fault, only the top ten. Fix, sort by name, scan once.
- [ ] **S2. Unassigned was read too.** Fault, an assistant that tags its own links lands there. Fix, add its source.
- [ ] **S3. Campaign names were scanned for assistants.** Fault, visits under a tag nobody here made. Fix, note it as the assistant's own.
- [ ] **S4. Chat widgets on your own site are not counted.** Fault, a support bot's domain. Fix, exclude it.
- [ ] **S5. Tools that only have AI in the name are not counted.** Fault, a writing tool's blog that links to you. Fix, plain referral.
- [ ] **S6. Staff tests are out.** Fault, half of last month's visits are the marketing team trying prompts. Fix, the internal filter, or a note.
- [ ] **S7. Bots posing as visits are out.** Fault, one source, zero engagement, one city. Fix, leave it out and name it.
- [ ] **S8. Each source has one display name.** Fault, four rows for one assistant. Fix, group in the report.

## Numbers
- [ ] **N1. The count comes first.** Fault, a percent in the headline. Fix, visits, then share.
- [ ] **N2. Rates carry a range.** Fault, "5.1 percent". Fix, the script's range beside it.
- [ ] **N3. No rate under about 100 sessions.** Fault, 1 of 37. Fix, "one key event".
- [ ] **N4. Assistants are compared only when ranges are apart.** Fault, ranked on 6 against 2 events. Fix, one total.
- [ ] **N5. The same key events are used on both sides.** Fault, all events for one, leads for the other. Fix, one event.
- [ ] **N6. Engagement is not used as proof of quality alone.** Fault, long visits on a page with no next step. Fix, what they did next.
- [ ] **N7. Growth is read by quarter until there are 1,000 a period.** Fault, month to month swings told as news. Fix, quarters.
- [ ] **N8. Money is shown as a sum, not an average.** Fault, one large order gives a high value for each visit. Fix, orders and total, with the largest named.
- [ ] **N9. Assisted sales are looked at.** Fault, last click only, though people come back by name. Fix, new visitors from assistants who returned within 30 days, as a count.

## Landing pages
- [ ] **L1. The page loads and is the right one.** Fault, a 404 or an old address. Fix, redirect to the nearest true answer, not to the home page.
- [ ] **L2. Addresses that never existed are listed.** From the 404 report with an assistant as source. Fault, unread. Fix, a page or a redirect where several people were sent.
- [ ] **L3. Facts on it are true today.** Price, version, date, limits. Fault, last year's. Fix, first of all actions.
- [ ] **L4. The answer they came for is near the top.** Fault, below a long introduction. Fix, move it.
- [ ] **L5. A next step fits a visitor who already has the answer.** Compare, calculate, try, price, ask. Fault, "learn more". Fix, one step.
- [ ] **L6. It says who wrote it and when.** Fault, no date, no author. Fix, add true ones.
- [ ] **L7. It works for a visitor in the middle of the site.** Menu, brand line, way to the offer. Fault, a bare documentation page. Fix, one line on what you do and a link.
- [ ] **L8. The banner and pop ups do not cover it.** Fault, three things before the text. Fix, no pop up on a first visit.
- [ ] **L9. The tag is on it.** Documents, help centre, PDF. Fault, untracked, so the count is too low. Fix, tag the HTML. For a PDF, link back to a page.
- [ ] **L10. Pages you expected and do not see are listed.** Fault, only winners are read. Fix, check that they can be fetched and read without scripts.

## Search surfaces
- [ ] **G1. AI answers inside search are described, not counted, in GA4.** Fault, "AI Overviews sent 400". Fix, "inside Organic Search sessions, not separable there", and take clicks from Google's generative AI report.
- [ ] **G2. Any figure from Search Console stands on its own line.** Fault, added to assistants or to clicks. Fix, its own line and label.
- [ ] **G3. The report's name and definition were read this quarter.** Fault, from memory. Fix, its help page, with the date.
- [ ] **G4. Impressions up and clicks down is not blamed on AI alone.** Fault, no look at the results page. Fix, search the top queries and see.
- [ ] **G5. Bing's own tool is looked at if it matters in your market.** Fault, one search engine stands for all. Fix, its webmaster tool, on its own line.
- [ ] **G6. Brand searches are watched beside it.** Fault, ignored. Fix, a rise with no campaign can be people who read an answer first. A clue only.

## Hidden visits
- [ ] **H1. The report says they exist.** Fault, "total AI traffic". Fix, "visible visits from assistants".
- [ ] **H2. Direct on deep pages is charted, new visitors only.** Fault, all of Direct. Fix, leave out home, log in and mailed pages.
- [ ] **H3. Known causes of Direct are removed first.** Untagged mail, app, PDF, chat. Fault, all of it is given to AI. Fix, `utm-tracking`.
- [ ] **H4. The word used is "probably".** Fault, a figure. Fix, a sentence.
- [ ] **H5. The form asks.** Fault, no option for AI in "how did you hear". Fix, add one, with a yes.
- [ ] **H6. Sales calls are asked.** Fault, nobody notes it. Fix, one field in the CRM.
- [ ] **H7. No factor is applied.** Fault, "times three for hidden". Fix, remove it.

## Server logs
- [ ] **F1. Fetches are never called visits.** Fault, 9,000 "AI visitors". Fix, "9,000 fetches by crawlers".
- [ ] **F2. Kinds are apart.** Gathering, search index, and a person's question. Fault, one total. Fix, by the names each company publishes.
- [ ] **F3. Names were checked against published addresses.** Fault, a scraper with a borrowed name. Fix, drop those that fail.
- [ ] **F4. Status codes were read.** Fault, half of the fetches got 403 or 404. Fix, the firewall rule or the links, by the owner's decision.
- [ ] **F5. The robots file says what the owner wants.** Fault, a plugin blocks or allows by default. Fix, ask, then set it on purpose.
- [ ] **F6. Pages fetched and never visited are listed.** Fault, unread. Fix, a hint for L10, no more.

## Report
- [ ] **W1. The first line answers "does it matter yet".** Fault, a table first. Fix, yes, no or not yet, with the count.
- [ ] **W2. The missing part is named.** Fault, left out. Fix, one line on apps, copied links and search answers.
- [ ] **W3. The rule's date is under the table.** Fault, old and new rules compared. Fix, rebuild the past with today's rule.
- [ ] **W4. The built in channel is shown beside yours once.** Fault, two teams quote two numbers. Fix, say which is used.
- [ ] **W5. Each finding has a page and a step.** Fault, "optimise for AI". Fix, page, change, person.
- [ ] **W6. Outside figures have a name and a date, or are out.** Fault, "studies show". Fix, remove.
- [ ] **W7. The next look has a date.** Fault, daily watching of 7 visits. Fix, monthly.

## By site

| Site | Run first | The usual surprise |
|---|---|---|
| Software | L7, L9, H6 | Documentation gets the visits and has no link to the product |
| Online store | N8, L3, L1 | Sold out products and old prices |
| Publisher | L5, N9, G4 | Many reads, no reason to stay |
| Local business | H5, G6, Q3 | Almost no clicks, people call after reading |
| Services, long sale | H6, N9, W1 | Two leads worth more than all the visits |
| Reference or data site | F1, L2, L6 | Many fetches, few visits |

## Finding a new assistant
1. Sort all sources with more than five sessions by first date seen.
2. Open each unknown one. Is it a tool that answers questions and links out.
3. Look at its landing pages. Deep pages with questions as titles are typical.
4. Add its domain to the rule and to the script's list if you keep a copy.
5. Rebuild the last period with the new rule before comparing.

## Reading a change

| Seen | First suspect | Check |
|---|---|---|
| One assistant falls to zero | Its address changed | S1, R9 |
| All fall on one date | Tag or banner | `tracking-debugging` |
| One page loses its visits | It moved, or its facts were overtaken | L1, L3 |
| Jump in a week | Staff tests, a viral prompt, a bot | S6, S7 |
| Slow rise in visits, flat key events | Pages with no next step | L5 |
| Visits flat, brand searches up | Answers are read without a click | H5, G6 |

## Same page comparison, worked
Figures are illustrative. Site wide, assistants convert at 5.0 percent and search at 1.8.

| Page | Assistants, sessions and leads | Search, sessions and leads |
|---|---|---|
| Comparison guide | 300, 21 | 2,000, 130 |
| Blog posts | 200, 3 | 30,000, 390 |
| Pricing | 100, 6 | 1,500, 85 |

On the guide it is 7.0 against 6.5 percent. On pricing 6.0 against 5.7. On posts 1.5 against 1.3. The gap site wide is almost all mix. Assistants send people to pages that convert anyway. The right sentence is "assistants send visitors to our best pages", not "AI visitors are twice as good".

## Fix methods, smallest first
1. **Rule order or OR.** Two minutes. Proof, the channel fills and Referral falls by the same count.
2. **Dead landing address.** Redirect. Proof, status 200 on a click.
3. **Wrong fact on a cited page.** Correct it, date it. Assistants may repeat the old one for a while.
4. **No next step.** One link or tool that fits. Proof, clicks on it by visitors from assistants, as a count.
5. **Missing tag on documents.** Add it, annotate, since the count will jump.
6. **Survey option.** Add it, read after 100 answers.
7. **Needs approval.** Channel groups in a shared property, robots rules, form changes.

## Keeping it current
- **Monthly.** Source table, top five pages, 404 list. Fifteen minutes.
- **Quarterly.** Rule against all sources, names of agents, the definition of Google's report, survey answers.
- **After any redesign.** L1, L2 and L9.

## Replies to common questions
- **"Is it growing."** "From 180 to 240 visits a quarter. Too few to call a trend."
- **"Should we block them."** "Blocking crawlers is the owner's choice. It does not remove what was already gathered, and this report cannot show what it would cost."
- **"Can we get more."** "Start with the pages already cited. Make them right, and give them a next step."
- **"Why does another tool show more."** "It may count fetches, or guess the hidden part. Ask how it counts."
