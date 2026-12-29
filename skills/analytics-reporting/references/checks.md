# Report checks, reading methods and layouts by business

Use the first four blocks before writing and the fifth before sending. Tick a line only after doing it. A line that fails goes into the data notes with what it affects.

## Contents
Data D1 to D14. Sums N1 to N12. Causes C1 to C12. Honesty H1 to H9. Page W1 to W12. What to report by business. How to read each source. Finding the driver in fifteen minutes. Cases that need care. Fix methods.

## Data
- [ ] **D1. No missing days.** Count the rows. Fault, 27 days beside 28. Fix, find the gap, or compare the same days only.
- [ ] **D2. Same weekdays on both sides.** Fault, a month with five weekends beside one with four. Fix, 28 days against 28.
- [ ] **D3. The last days are settled.** Pull the same day twice, a day apart. Fault, it moved. Fix, end the period earlier.
- [ ] **D4. Last report's numbers still pull the same.** Fault, a difference nobody mentions. Fix, one line on why, and the corrected figure.
- [ ] **D5. The tracking log is read.** Tags, banner, filters, key events, definitions. Fault, a change inside either period. Fix, the KPI gets "not judged".
- [ ] **D6. The site log is read.** Releases, price changes, stock, outages, new pages. Fault, a price rise nobody told marketing about. Fix, put the dates on the trend.
- [ ] **D7. The capture share is normal.** GA4 orders or leads over the record, both periods. Fault, it moved by more than about 5 points. Fix, report from the record and hand over to `data-reconciliation`.
- [ ] **D8. Junk is out.** Test orders, spam leads, a bot spike. Fault, a rise in sessions with no engagement. Fix, show the figure without it and say so.
- [ ] **D9. Filters are the same.** Country, device, brand terms. Fault, a saved report with a filter from another job. Fix, read the filter bar aloud.
- [ ] **D10. One time zone and one currency.** Fault, spend in one currency and sales in another. Fix, one rate for the period, stated.
- [ ] **D11. Definitions are last month's.** Fault, "leads" now includes chat. Fix, both versions for one period, side by side.
- [ ] **D12. Spend is whole.** Fees, tools and production, if the KPI is cost for each customer. Fault, media only in one month. Fix, one rule.
- [ ] **D13. Refunds and cancellations are treated the same way.** Fault, last month is after refunds and this month is before. Fix, state "refunds to date" on both.
- [ ] **D14. Sampling and withheld rows are noticed.** Fault, an exploration quoted as exact. Fix, a standard report or a shorter range.

## Sums
- [ ] **N1. Changes come from the script or a second calculation.** Fault, read off a tile. Fix, run it.
- [ ] **N2. Rates come from totals.** Fault, 28 daily rates averaged. Fix, total results over total visits.
- [ ] **N3. Percent and points are not mixed.** From 2 to 3 percent is up 1 point, or up 50 percent. Fault, "conversion rate up 1 percent" for a rise of 1 point. Fix, write points for rates.
- [ ] **N4. Counts stand beside percents on a small base.** Under about 100, lead with the count. "From 4 to 7", not "up 75 percent". Fault, a headline built on seven leads. Fix, move the percent out and show the two counts.
- [ ] **N5. People are not added over days, channels or months.** Fault, the sum of daily users. Fix, pull the total for the whole period.
- [ ] **N6. Rows add up to the total, or a line says why.** Fault, a top ten list read as the whole. Fix, an "all other" row.
- [ ] **N7. Averages are checked for one large order.** Take the largest out and work it out again. Fault, the story vanishes. Fix, say so, or use the middle value.
- [ ] **N8. The mix is checked.** A total rate can fall while every channel's rate holds, because a low rate channel grew. Fault, the page is rebuilt when only the traffic changed. Fix, show the rate by channel before blaming the page.
- [ ] **N9. The change is held against the usual range.** Highest and lowest of eight like weeks or more. Fault, a story about ordinary movement. Fix, "within the usual range".
- [ ] **N10. Year on year is fair.** Movable holidays, sales weeks, a new country. Fault, Easter in one period and not in the other. Fix, line up the event and not the date.
- [ ] **N11. Money is worked out from money.** Return is revenue over spend from the record, not a platform's ratio. Fault, a platform that claims more revenue than the store took. Fix, show both with labels if the reader knows the platform's.
- [ ] **N12. Rounding does not break the page.** Fault, 33, 33 and 33 beside a total of 100. Fix, a note, or one more digit.

**A mix example.** Illustrative numbers. Last month, search 1,000 visits at 4 percent and social 1,000 at 1 percent, 50 leads from 2,000, a rate of 2.5 percent. This month, search 1,000 at 4 percent and social 3,000 at 1 percent, 70 leads from 4,000, a rate of 1.75 percent. The rate fell by nearly a third and nothing got worse. Leads rose by 20. The honest line is "more low intent visits, no change on the page".

## Causes
- [ ] **C1. The date fits.** Fault, the fix went live on the 20th and the rise began on the 12th. Fix, drop the claim.
- [ ] **C2. The place fits.** A change to one page cannot explain a rise everywhere. Fault, a sitewide rise credited to one new article. Fix, look for something as wide as the effect.
- [ ] **C3. The size fits.** Work out the most the cause could give. Fault, a page with 300 visits "explains" 200 more leads. Fix, keep looking.
- [ ] **C4. The untouched part was checked.** Fault, it rose as much. Fix, call it the market or the season.
- [ ] **C5. Tracking was ruled out first.** Fault, a cause argued for a week, then found to be a tag. Fix, D5 and D7.
- [ ] **C6. Stock, price and competitors were asked about.** One message to the person who knows. Fault, a marketing story for a sold out product. Fix, ask first, and put the answer in the data notes.
- [ ] **C7. Ads were checked against organic.** Fault, a rise in brand clicks after a brand campaign was paused, sold as an SEO win. Fix, add both.
- [ ] **C8. Late results are not judged early.** Fault, last week's leads "do not close". Fix, compare at the same age.
- [ ] **C9. A swing back to normal is called that.** Fault, a poor month followed by an ordinary one, sold as recovery. Fix, compare with the usual range, not with the low point.
- [ ] **C10. One cause has one word.** Because, most likely, may be, not known. Fault, "because" on one source and a hunch. Fix, the table in the templates.
- [ ] **C11. The opposite was tried.** Ask what would be true if the cause were wrong, and look once. Fault, only the evidence that agrees was looked for. Fix, write down what you looked at.
- [ ] **C12. Only the few that matter.** Usually two or three. Fault, eight bullet reasons, which means none. Fix, the ones that explain most of the change in counts.

## Honesty
- [ ] **H1. The worst KPI is on the first page.** Fault, it sits in an appendix. Fix, put it in the scorecard with its status.
- [ ] **H2. Work with no effect is named.** Fault, it disappears. Fix, keep, change or stop.
- [ ] **H3. Last period's actions are all listed.** Done, late with a new date, or dropped with a reason. Fault, one has quietly gone. Fix, copy the old list in before writing the new one.
- [ ] **H4. Last period's forecast is compared with the result.** Fault, a forecast nobody returns to. Fix, one line, no excuse.
- [ ] **H5. A result nobody worked for is not claimed.** Fault, "our strategy delivered" in a month with no work on that channel. Fix, write "not our work" and the likely cause.
- [ ] **H6. The starting point of any chart was not chosen for looks.** Fault, it begins at the lowest month. Fix, thirteen months.
- [ ] **H7. Missing sources are named.** Fault, a gap the reader finds first. Fix, the skipped line.
- [ ] **H8. Estimates are labelled.** Modelled conversions, partial months, projections. Fault, a projection printed like a result. Fix, the word "estimate" beside the number.
- [ ] **H9. Corrections are at the top.** Fault, a quiet change to an old figure. Fix, "last month we said, it was".

## Page
- [ ] **W1. The headline holds a result, a comparison and a cause.** Fault, "November performance update". Fix, finish the sentence in the fix list below.
- [ ] **W2. The decision needed is second.** Fault, it waits on the last page. Fix, move it under the headline, with your recommendation.
- [ ] **W3. Every KPI has a comparison and a status.** Fault, a row with a number and nothing else. Fix, add both, or remove the row.
- [ ] **W4. Good direction is plain.** Cost down is good. Fault, a red arrow on a cost that fell. Fix, a word, not only a colour.
- [ ] **W5. No unexplained word.** Give it to someone outside marketing and count their questions. Fault, more than two questions. Fix, replace the word, or explain it once.
- [ ] **W6. One number in a sentence where possible.** Fault, five in a row. Fix, keep the one that matters, move the rest to the table.
- [ ] **W7. Chart titles say what the chart shows.** Fault, "Sessions by week". Fix, "Sessions fell in the second week and recovered".
- [ ] **W8. The same number is the same everywhere.** Headline, table, chart, email. Search for each. Fault, 2.3 percent in the text and 2.4 in the table. Fix, copy each from the script output, never retype.
- [ ] **W9. Each action has a verb, one owner, one date and what it should move.** Fault, "the team will look into it". Fix, the pattern in the fix list below.
- [ ] **W10. It fits the length for this reader.** Fault, two pages for an owner with five minutes. Fix, cut the section nobody would miss.
- [ ] **W11. No customer can be recognised.** Fault, a name, an order number or a segment of one. Fix, group it or take it out.
- [ ] **W12. It reads well where it will be read.** Open it on a phone and as a PDF. Fault, a table cut off at the edge. Fix, fewer columns, or the table as bullets.

## What to report by business

| Business | Scorecard, in this order | The driver to look at first | A common mistake |
|---|---|---|---|
| Lead generation | Accepted leads, share accepted, cost for each, pipeline value | Form or call route, then channel | Praising lead count while quality falls |
| Online store | Revenue after refunds, orders, new customers, spend over revenue | Stock and price, then device | Reading a sold out product as a page fault |
| Subscription software | New paying accounts, activated share, trials, cost for each | Sign up step, then source | Total accounts, which only ever rises |
| Publisher | Returning readers, subscribers won, revenue for each thousand visits | Section, then referrer | One viral article called growth |
| Local business | Calls answered, bookings, direction requests, reviews | Opening hours and season | Site visits as the headline |
| Bookings | Confirmed bookings, value, cancelled share, days ahead | Booking window, then price | Mixing booking day and stay day |
| Several countries | Each country on its own, then the total | Currency and local holidays | A total that hides one falling market |

For each, three to five rows. Everything else goes into a table at the end or stays out.

## How to read each source
**The store or CRM.** Pull by the date the order or lead was made. Write down which states count. Leads change state after the report, so give the date of the pull.

**GA4.** Use session source for "where did this visit come from" and first user source for "how did they find us". Say which. Read Direct and Unassigned as "not known", never as a channel that did well.

**Search Console.** Clicks for results, impressions for reach, position only for one query or page over time. An average position can worsen because you now show for more searches. Split brand terms from the rest before any claim about search work.

**Ad platforms.** Spend is reliable. Conversions are the platform's own claim with its own window. Print the window. Do not add platforms together.

**Email.** Opens are weak evidence, since some mail programs load images by themselves. Use clicks, replies and orders.

**Social.** Reach and reactions describe the post. Visits and leads describe the business. Keep them in separate rows.

**Sales team.** Ask one question each period. "What are people saying this month that they did not say last month." It often explains more than a chart.

## Finding the driver in fifteen minutes
1. **Total.** What moved, in counts. Is it outside the usual range. If not, stop here and say so.
2. **Volume or rate.** Results are visits times rate. Work out what the change would be with only one of them moving. The larger one leads.
3. **Channel.** Sort by change in counts, not by percent. The top one or two usually hold most of it.
4. **Inside that channel.** Volume moved, open campaign, query or referrer. Rate moved, open landing page, then device.
5. **Date.** Daily line for that slice only. A step has an event behind it. A slope has a trend behind it.
6. **Log.** What happened on that date.
7. **Test the claim.** C1 to C4, then choose the word.
8. **Write one line.** "Leads fell by 31. 26 of those came from paid search on phones after the 14th, when the form was replaced. Most likely because of the form."

**Volume and rate, worked.** Illustrative. Before, 10,000 visits at 3.0 percent, 300 leads. After, 9,000 at 2.5 percent, 225. Visits alone would give 9,000 at 3.0, which is 270, so 30 of the 75 lost. The rate gives the other 45. The rate leads, so begin with the page.

## Cases that need care
- **A partial month.** Compare the same number of days, or wait. Never stretch 12 days into a month without calling it a projection.
- **A new site or a new domain.** Two baselines. No status until three periods have passed.
- **A consent banner went live.** GA4 falls while orders hold. Report from the record and mark the date.
- **A campaign with a long sale.** Give what is known now, what is expected late, and the date of the final count.
- **One large customer.** Show the figure with and without.
- **A record month.** Say since when, and in what. Then ask whether spend was a record too.
- **Two readers want different things.** Two versions from the same numbers, never one long one.
- **The numbers came by screenshot.** Copy them into a table, mark them "from a screenshot", and ask for the export.
- **Somebody asks to soften it.** Change the tone, keep the number and the cause word.

## Fix methods, smallest first
1. **No comparison.** Add the period before and the same weeks last year.
2. **Too long.** Keep headline, decision, scorecard, actions. Move the rest to an appendix and see who asks for it.
3. **Weak headline.** Finish this sentence. "We won or lost X against Y because Z."
4. **Vague action.** Verb, thing, owner, date, KPI. "Improve landing pages" becomes "Cut the quote form to five fields, by a named owner, by the 12th, to lift the lead rate".
5. **Unsupported cause.** Lower the word by one level, or run one check and keep it.
6. **Numbers disagree between reports.** Choose the record, state it at the top, correct the older report by date.
7. **No target.** Offer the usual range now and a target as an open question.
8. **Nobody reads it.** Ask what they decided last month. Build the next one around that decision, or stop sending it with a yes.
