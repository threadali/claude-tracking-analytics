# Reports and side evidence for AI traffic

## Build the channel group
1. Admin, data display, channel groups. Copy the default. The default itself stays as it is.
2. Add a channel, name it AI assistants, with the source rule and the medium rule joined by OR.
3. Drag it above Referral and above Organic Search. Order decides, the first match wins.
4. Save, open the traffic acquisition report, switch the primary dimension to the new group.
5. Check three things. ChatGPT sits in the new channel, Google organic did not move, Referral fell by the same count.
6. If your own site or a partner has a name that the rule matches, narrow the rule.

## Monthly sheet
| Column | From |
|---|---|
| Month | |
| Assistant sessions, by source | The channel group |
| Share of all sessions | Same report |
| Engaged sessions, key events, revenue | Same report |
| Top five landing pages | Landing page report, filtered to the channel |
| New landing pages this month | Compared with last month |
| Direct sessions to deep pages | Exploration below |
| Google AI clicks and impressions, if shown | The generative AI performance report in Search Console, on its own line, never added. It can be missing on sites with few such impressions |

## The landing page read
For each of the top ten pages write four things.
- **Type.** Comparison, how to, definition, price, tool, product, documentation.
- **What an assistant could quote.** A table, a number, a list of steps, a clear definition near the top.
- **Next step.** What a visitor can do there. None is the most common finding.
- **Still right.** Read it. An assistant sends people to old pages too.

## Direct to deep pages
A clue to hidden visits, never a count.
1. Exploration, sessions by landing page, filter channel Direct.
2. Leave out the home page, log in, account, and anything printed or mailed.
3. New visitors only.
4. Plot by week beside assistant referrals.
5. If both rise on the same pages, say "probably includes some assistant visits".
6. If Direct rises on pages assistants never link to, look for lost campaign tags instead.

## Ask people
Add "An AI assistant, such as ChatGPT" to the list under "how did you hear about us". It finds people who read an answer, never clicked, and came later by name. It is often the only evidence of that route.

## Server logs
Logs show what GA4 cannot, namely fetches by assistants themselves.

| Fetch | Means | Does not mean |
|---|---|---|
| A crawler that gathers pages | Your page may be used later | A visit, or a mention |
| A fetch made while a person asks | Somebody's question led to your page just now | That it was cited or clicked |

- Names of these agents change. Take the current list from each company's own page.
- Anyone can fake a name. Check the address ranges the companies publish before counting.
- Count pages, not hits. Which pages are fetched is the useful part.

## Say it in a report
- Good. "Assistants sent 603 visits in 90 days, 1.2 percent as many as search. Four comparison pages took most of them. Visits with no referrer are not in this count."
- Bad. "AI traffic grew 300 percent." From what, to what.
- Bad. "Our AI visibility is up." Visits are not mentions. Mentions need a separate check of the answers themselves.
