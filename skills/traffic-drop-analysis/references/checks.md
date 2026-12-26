# Drop and spike checks

Run these beside the steps in the skill. Record each id as `pass`, `fail`, `na` or `unchecked`, with the date, the place and the count seen. A fault here is a fault in the diagnosis or in the site. Every line gives the check, the fault and the fix.

## Contents
The question Q1 to Q6. Size S1 to S9. Real or measured M1 to M12. Place P1 to P9. Search G1 to G12. Other channels H1 to H11. Sales and leads L1 to L9. Proof F1 to F7. By site. Which report settles which question. Pairs that are easy to mix up. Recovery, smallest first. Words for the client.

## The question
- [ ] **Q1. The metric is named exactly.** Sessions, users, clicks, orders or revenue. Fault, "traffic" used for two of them in one thread. Fix, write the metric, the tool and the report name at the top.
- [ ] **Q2. Both sides come from the same tool and report.** Fault, last month from a dashboard and this month from GA4. Fix, pull both periods again from one place.
- [ ] **Q3. Filters and segments are the same on both sides.** Fault, a saved report gained a country filter between the two exports. Fix, clear all, export again.
- [ ] **Q4. The definition did not change.** Look for a new key event, a renamed event, a changed channel group. Fault, "leads" now holds two events where it held one. Fix, count the old definition in both periods.
- [ ] **Q5. The person who noticed is asked what they saw.** Fault, the work explains a different number from the one that worried them. Fix, ask for the screenshot.
- [ ] **Q6. The change log is asked for before any theory.** Site, container, banner, prices, ads, email, host. Fault, only marketing was asked. Fix, ask the developer and the shop team too.

## Size
- [ ] **S1. Full weeks on both sides.** Fault, one side holds an extra weekend. Fix, move the end date.
- [ ] **S2. The latest days are left out.** Fault, days still being processed look like a fall. Fix, end the period two or three days ago.
- [ ] **S3. Last year is matched by weekday.** Fault, the same dates compared, so a Sunday sits against a Monday. Fix, shift by 364 days.
- [ ] **S4. The normal range is known.** Take the highest and lowest of the last eight comparable weeks. Fault, the new week is inside them and is called a drop. Fix, say it is noise and close.
- [ ] **S5. The earlier period was normal.** Fault, it held a sale, a press story or a bot wave. Fix, use the period before that as the base.
- [ ] **S6. The first bad day is found on a daily chart.** Fault, "sometime in March". Fix, chart by day, then by hour if the tool keeps hours.
- [ ] **S7. Slow slides are not dated to one day.** Fault, a cause is matched to a date that is only where someone looked. Fix, chart by week and name the month the slope starts.
- [ ] **S8. The count stands beside the percent.** Fault, "down 50 percent" for 8 against 4. Fix, both figures, and no cause claimed on a handful.
- [ ] **S9. Money is attached where it can be.** Fault, the fall is in pages that never led to a sale and nobody says so. Fix, show orders or leads from the lost segment in the earlier period.

## Real or measured
- [ ] **M1. The backend is read for the same days.** Fault, skipped since GA4 "looks right". Fix, get orders or leads by day, even as a rough count.
- [ ] **M2. The tag is present on each page type.** View source on home, category, product, article, form, checkout. Fault, one template lacks it. Fix, restore the snippet, hand to `tracking-debugging`.
- [ ] **M3. One page view leaves for one page.** Fault, none, or two. Two before the date and one after it means the old number was wrong. Fix, restate the old period.
- [ ] **M4. Accept and reject were both pressed.** Fault, accept no longer lets the tag fire until the next page. Fix, `consent-mode`.
- [ ] **M5. The share that accepts is compared across the date.** Fault, the banner's own report steps down the same day. Fix, treat the gap as unmeasured visits, not lost ones.
- [ ] **M6. Container versions are read by date.** Fault, a version went live within a day of the fall and nobody opened it. Fix, compare it with the one before, item by item.
- [ ] **M7. Property settings are read by date.** Filters, domain list, unwanted referrals. Fault, an internal filter set to active that week. Fix, check the address it removes.
- [ ] **M8. Hostnames are listed for both periods.** Fault, a shop subdomain or a country domain is missing in the second. Fix, find why its pages lost the tag.
- [ ] **M9. Browsers are compared.** Fault, one browser fell and the rest held. Fix, open the site in that browser and read the console.
- [ ] **M10. Bots are looked for in the earlier period.** Fault, the high month was fed by one city with almost no engagement. Fix, take it out of both sides and measure again.
- [ ] **M11. The site was up.** Ask for the host's log or uptime record. Fault, hours of errors. Fix, count the lost hours before looking for another cause.
- [ ] **M12. Server logs are used if they exist.** Page requests from people, by day. Fault, logs steady and GA4 down. Fix, measurement, and the case is nearly closed.

## Place
- [ ] **P1. The same grouping is used on both sides.** Fault, a channel definition was edited. Fix, group by source and medium, which nobody edits.
- [ ] **P2. The largest mover is split again.** Fault, the write up stops at "organic is down". Fix, split by landing page, then device or country.
- [ ] **P3. Landing pages are grouped by type.** Product, category, article, tool, home. Fault, a list of 400 addresses. Fix, group by folder, then name the five largest.
- [ ] **P4. Moved addresses are joined.** Fault, an old page "lost everything" and a new one "came from nowhere". Fix, map old to new and add them before comparing.
- [ ] **P5. Gains are read as well as losses.** Fault, a gain equal to the loss sits in another row. Fix, check for relabelled visits before calling anything lost.
- [ ] **P6. Unassigned and `(not set)` are included.** Fault, they were filtered out and hold the missing visits. Fix, keep every row, so that rows add to the total.
- [ ] **P7. New and returning are compared.** Fault, only returning fell, which points to email, the app, or cookies being cleared, and was read as search. Fix, look at those first.
- [ ] **P8. Rows add up to the total shown.** Fault, a gap of more than about 5 percent. Fix, look for withheld rows or a user metric, which does not add across rows.
- [ ] **P9. Unaffected segments are listed.** Fault, only the losers are shown. Fix, name two that held, since a cause has to explain them too.

## Search
- [ ] **G1. The right property is open.** Domain or address prefix, www or not. Fault, a prefix property that misses half the site. Fix, use the domain level one.
- [ ] **G2. Search types are apart.** Web, image, video, news. Fault, an image loss read as a ranking loss. Fix, set the type.
- [ ] **G3. Brand and other queries are apart.** Fault, a fall in brand searches blamed on content. Fix, filter by the name and its misspellings.
- [ ] **G4. Average position is not read alone.** Fault, it improved because weak queries vanished. Fix, follow a fixed set of twenty queries that mattered before.
- [ ] **G5. Lost pages are inspected.** Take the five with the largest loss. Fault, a page is out of the index and nobody looked. Fix, read the reason given and undo it.
- [ ] **G6. Every release since the good period is checked for robots, noindex and canonical changes.** Fault, a staging rule went live. Fix, remove it, then ask for a recheck of key pages.
- [ ] **G7. The rendered page still holds the text and links.** Fault, content now loads only after a tap or a script error. Fix, put it back into the first HTML.
- [ ] **G8. Two of your own pages do not swap.** Fault, the query is steady while its page alternates week by week. Fix, pick one, link to it, merge the other.
- [ ] **G9. The results page is looked at.** Search the top five lost queries in a clean browser set to the right country. Fault, position held and an answer box or shopping block now sits above. Fix, call it a layout change, not a ranking loss.
- [ ] **G10. The replacements are read.** Who sits where you sat, and what does their page do. Fault, "we need more content" with no page compared. Fix, three differences written for each lost page.
- [ ] **G11. An update is matched by date and by shape.** Fault, named because one was running. Fix, show the dates from the search engine's own page and the page type that moved.
- [ ] **G12. A move of site or address is checked end to end.** Old address, one redirect, new address, 200. Fault, chains or everything sent to the home page. Fix, one to one redirects for pages that earned visits.

## Other channels
- [ ] **H1. Paid is compared in its own account.** Clicks there, sessions here. Fault, clicks steady and sessions down. Fix, the landing page, the tag or the redirect, not the ads.
- [ ] **H2. Billing and disapprovals are opened first.** Fault, a declined card read as weak demand. Fix, restore and set an alert to two people.
- [ ] **H3. Spend is put beside paid visits.** Fault, a planned budget cut reported as a fall. Fix, show cost for each visit in both periods.
- [ ] **H4. Automated campaigns are checked for where the money went.** Fault, same spend moved from search to cheap placements. Fix, compare by placement or network if the account shows it.
- [ ] **H5. Email volume is compared before rates.** Fault, one newsletter fewer explains it. Fix, visits for each send.
- [ ] **H6. An email link is clicked and followed.** Fault, the link tool's domain expired or strips tags. Fix, repair and note the dates.
- [ ] **H7. Direct is split by landing page.** Fault, deep pages with new visitors read as brand strength. Fix, treat as lost source and look for the untagged link.
- [ ] **H8. The top ten referrers are listed for both periods.** Fault, one is gone. Fix, open the page that linked and ask its owner.
- [ ] **H9. A payment or login provider is not the riser.** Fault, referral up as another channel falls. Fix, the unwanted referrals list, for visits from now on.
- [ ] **H10. Social is read by post.** Fault, one popular post made the base. Fix, compare the median post.
- [ ] **H11. Offline activity is asked for.** Radio, events, print, a television mention. Fault, brand and Direct fell the week a campaign ended and nobody knew. Fix, add it to the log.

## Sales and leads
- [ ] **L1. The rate and the count are apart.** Fault, "conversion is down" when visits fell and the rate held. Fix, show both.
- [ ] **L2. The form or checkout is completed on a phone.** Ask before a real send. Fault, a covered button, an error that is not shown. Fix, the same day.
- [ ] **L3. Each payment method is compared.** Fault, one at zero since a date. Fix, the provider's status and the store's settings.
- [ ] **L4. The lead reaches a person.** Fault, forms sent, emails landing in spam. Fix, the mail route, then recover the lost ones from the form's own store.
- [ ] **L5. Stock of the best sellers is checked by day.** Fault, visits held, the main product was out. Fix, show sales without it.
- [ ] **L6. Price, delivery cost and promise are compared.** Fault, a threshold for free delivery rose that week. Fix, name it as the likely cause and suggest a test.
- [ ] **L7. A coupon or sale that ended is named.** Fault, the week after a sale is compared with the sale. Fix, use the week before the sale.
- [ ] **L8. Sales are read by order date.** Fault, revenue moved to ship or pay date. Fix, one date for both periods.
- [ ] **L9. Staff and test orders are out of both sides.** Fault, a training week lifted the base. Fix, remove by email domain or name.

## Proof
- [ ] **F1. The cause comes before the effect.** To the hour if a release is blamed. Fault, the release was in the afternoon and the fall began that morning. Fix, drop it.
- [ ] **F2. The cause explains what held.** Fault, a site wide cause with one country unaffected. Fix, look for the difference in that country.
- [ ] **F3. The size is estimated.** Fault, a page worth 2 percent of visits is blamed for a fall of 20. Fix, add the parts and state what is left.
- [ ] **F4. A second source is named, or its absence is.** Fault, two reports from GA4 counted as two sources. Fix, one of them must be outside GA4.
- [ ] **F5. The runner up is written down.** Fault, only the favourite was tested. Fix, one line on why it lost.
- [ ] **F6. Causes are shared out when there are several.** Fault, all of the fall given to the first one found. Fix, a table that adds up to the total, with an unexplained row.
- [ ] **F7. The test that would prove it wrong is stated.** Fault, a cause that fits any outcome. Fix, "if this is right, X returns by this date".

## By site

| Site | Run first | The usual surprise |
|---|---|---|
| Online store | L3, L5, L6, H4 | The top product was out of stock and its page still drew visitors |
| Lead generation | L2, L4, M2 | Forms worked, the emails did not arrive |
| Publisher | G2, H10, S5 | One story from a feed made last month, and one story cannot fall |
| Subscription software | P7, M8, Q4 | Log ins moved to another subdomain, so old members left the report |
| Local business | G3, L4, H11 | Calls and map visits held while the site fell |
| Several countries | P2, M5, S3 | One region's banner changed its default |
| New or small site | S4, S8 | The move is inside a normal week |

## Which report settles which question
- **Did people come.** Search Console, ad clicks, sends, server logs. GA4 is the one on trial.
- **Did they buy or ask.** The store or the CRM.
- **Which page.** Landing page in GA4 for all channels, page in Search Console for search.
- **When exactly.** The daily chart for the day, the release log for the hour.
- **What changed on the page.** The content system's revision list, or a public web archive for older copies.
- **What changed in tracking.** The container's version list and the property's change history.

## Pairs that are easy to mix up

| Looks like | Could also be | What tells them apart |
|---|---|---|
| Ranking loss | Fewer searches | Position on a fixed set of queries |
| Ranking loss | A new block above the results | Position holds, click rate falls, seen on the page |
| Search update | A release in the same week | Pages untouched by the release. Did they fall too |
| Banner effect | Real fall | Search Console and backend are not touched by a banner |
| Lost visits | Relabelled visits | Another row rises by about the same count |
| Weak offer | Broken step | One device or browser at near zero, against an even fall |
| Growth ended | Bots ended | Engagement and city of the visits that left |
| Season | Slow decline | Last year's curve has the same shape, or it does not |

## Recovery, smallest first
1. **Undo what broke.** A rule, a tag, a redirect, a paused campaign. Ask, then do. Proof, the affected page or tag seen working, not the chart.
2. **Annotate.** First bad day, last bad day, cause, who fixed it.
3. **Restate.** Tell everyone who reads the number which dates are wrong and by about how much. Do not fill the gap with invented figures.
4. **Repair pages that lost.** Worst first, one group at a time, dated, so that the effect can be seen.
5. **Reduce the risk.** An alert on the metric that failed, owned by a person, tested once by making it fire.
6. **Adjust the plan.** If demand fell, change the target and say why.
7. **Needs approval.** Rolling back a release, removing pages, moving budget, telling customers.

**How long to wait.** A tracking fix shows at once in the request and within a day or two in reports. A restored ad shows in days. Search takes weeks, and nobody can promise a date. Set a date to look, not a date to recover.

## Words for the client
- **Confirmed.** "Visits from search fell by about 1,900 a week from 4 March. The product pages were blocked by a rule added in that day's release. It was removed on 9 March."
- **Likely.** "The timing and the pages fit the new menu. We cannot rule out weaker demand until next week's figures."
- **Measurement.** "You did not lose these visitors. The site stopped counting some of them on 4 March. Orders held."
- **Unknown.** "Four causes are ruled out, listed below. The next check is the server log, due Thursday."

The figures above are illustrative. Avoid "Google punished us", "the algorithm" and "seasonality" with nothing beside them.
