# Reconciliation checks

`references/pairs.md` gives the route for each pair. These lines are the checks that hold whatever the pair, the traps in the exports themselves, and how to turn an explained gap into something the business can live with. Record each id as `pass`, `fail`, `na` or `unchecked`, with the file, column or record seen.

## Contents
The claim C1 to C6. Exports E1 to E10. Dates D1 to D7. Keys K1 to K8. Money V1 to V9. People, visits and leads P1 to P8. Matching M1 to M8. Causes X1 to X9. Bridge and record B1 to B7. By business. Clues in ten records. A worked value bridge. When the exports cannot be matched. Fix methods. The monthly watch. Words for the owner.

## The claim
- [ ] **C1. Each number can be produced again.** Open the report yourself with the same dates. Fault, a screenshot nobody can repeat. Fix, take a new reading and date it.
- [ ] **C2. The metric's exact name is written.** Total revenue, purchase revenue, net sales. Fault, "revenue" for two different metrics. Fix, copy the label from the screen.
- [ ] **C3. The definition is read from the tool's help, not guessed from its name.** Fault, two tools use "conversions" for different counts. Fix, one line each with the page read.
- [ ] **C4. Saved filters are known.** Fault, a view that leaves out one country. Fix, list every filter on both sides.
- [ ] **C5. The direction is checked first.** Fault, a gap the wrong way is explained with consent. Fix, look for repeats, tests or a second site.
- [ ] **C6. The decision behind the question is known.** Fault, a week spent on a gap that changes nothing. Fix, ask what will be done with the answer.

## Exports
- [ ] **E1. The export is complete.** Compare its row count with the screen's total. Fault, cut at a round number such as 1,000 or 5,000. Fix, export in parts, then join.
- [ ] **E2. The rows add up to the screen.** Fault, a gap inside one tool. Fix, settle that before comparing two.
- [ ] **E3. One row is one record.** Fault, one row for each line item, so an order with three products is counted three times. Fix, group by id.
- [ ] **E4. Ids arrived as text.** Fault, a spreadsheet dropped zeros or turned a long id into `1.23E+15`. Fix, import the column as text and export again.
- [ ] **E5. Dates arrived as dates.** Fault, day and month swapped on days up to the twelfth. Fix, use year first dates.
- [ ] **E6. Numbers use one format.** Fault, `1.299,00` read as text or as 1.299. Fix, set the region at import.
- [ ] **E7. Hidden rows and totals are out.** Fault, the grand total is a row in the data. Fix, delete it from the copy.
- [ ] **E8. The column set is the smallest that works.** Fault, names and emails came along. Fix, ask for a new file and do not keep the first.
- [ ] **E9. Each file has its source, time and filters in its name or a note.** Fault, `export (4).csv`. Fix, rename on arrival.
- [ ] **E10. Sampling, thresholds and an `(other)` row are looked for.** Fault, small rows are missing from the analytics side. Fix, a shorter range, fewer columns, or the raw export.

## Dates
- [ ] **D1. Time zones are written for both.** Fault, unknown on one side. Fix, find the setting, or place one known order on both.
- [ ] **D2. The date means the same event.** Placed, paid, shipped, clicked. Fault, a month end moves between them. Fix, choose placed for tracking questions.
- [ ] **D3. The edges are tested.** Drop the first and last day and compare again. Fault, the gap shrinks. Fix, D1.
- [ ] **D4. The period is closed.** Fault, the last days still fill, on the ad side most of all. Fix, end earlier.
- [ ] **D5. Clock changes are considered.** Fault, one odd hour in spring and autumn. Fix, note it and go on.
- [ ] **D6. The gap is charted by day.** Fault, one share for the month hides three days at zero. Fix, chart, then treat the bad days apart.
- [ ] **D7. Late records are known.** Fault, orders entered on Monday for the weekend. Fix, use the real order time if the record has it.

## Keys
- [ ] **K1. Both sides hold the same key.** Take one real order and find it in both. Fault, internal id against customer number. Fix, a lookup from the store.
- [ ] **K2. Keys are cleaned the same way.** Prefix, spaces, capitals, zeros. Fault, no match though both rows are there. Fix, clean both, keep the raw column.
- [ ] **K3. No key is blank.** Fault, blanks all "match" each other. Fix, count them as their own line.
- [ ] **K4. Keys are not used twice.** Fault, two shops share a number range. Fix, add the shop's name to the key.
- [ ] **K5. The key format did not change in the period.** Fault, everything after one date is missing. Fix, two rules, one for each side of the date.
- [ ] **K6. Edited or split orders keep a link to the first.** Fault, a suffix such as `-2` looks like a new order. Fix, match on the root, then review.
- [ ] **K7. Leads have a key.** Fault, none, so matching is by minute. Fix, a lead id on the form event from now on, and call this match an outline.
- [ ] **K8. The key holds nothing personal.** Fault, an email used as the id. Fix, change it before any more is sent.

## Money
- [ ] **V1. Tax is in or out on both.** Test one order by hand. Fault, steady percent difference equal to the tax rate.
- [ ] **V2. Shipping is in or out on both.** Fault, differences that repeat the shipping prices. Fix for V1 and V2, one definition, set at the source.
- [ ] **V3. Order discounts are treated alike.** Fault, one side shows the price before the coupon. Fix, compare only coupon orders to prove it.
- [ ] **V4. Gift cards and store credit are treated alike.** Fault, a paid order with value 0 on one side. Fix, decide if they are payment or discount.
- [ ] **V5. Refunds are in or out on both.** Fault, the store's net total against GA4's gross. Fix, use gross on both, then show refunds as their own line.
- [ ] **V6. Currency is the same.** Fault, amounts that differ by a steady factor for one country. Fix, compare in the paid currency.
- [ ] **V7. Rounding is not chased.** Fault, hours spent on cents. Fix, a tolerance, such as one cent for each line item.
- [ ] **V8. Fees and payouts are kept out.** Fault, the payment provider's payout compared with sales. Fix, compare its gross charges.
- [ ] **V9. Large orders are read one by one.** Fault, one trade order makes the whole gap. Fix, list the ten largest differences first.

## People, visits and leads
- [ ] **P1. The unit is the same.** People, sessions, visits, clicks, events. Fault, users against sessions. Fix, choose one that both can give.
- [ ] **P2. User counts are not added over days.** Fault, seven daily figures summed. Fix, one figure for the week.
- [ ] **P3. The site list is the same.** Fault, one tool counts the blog and the other does not. Fix, filter by hostname.
- [ ] **P4. Bots are treated alike.** Fault, server logs count them and analytics does not. Fix, filter the log by known bots and by behaviour.
- [ ] **P5. Consent and blockers fall on one side only.** Fault, ignored when comparing a tag with a server or an ad platform. Fix, read the decline share.
- [ ] **P6. Leads mean the same stage.** Fault, form sends against qualified leads. Fix, compare sends with created records, then show each stage below.
- [ ] **P7. Merged, spam and imported leads are counted.** Fault, the CRM's total after cleaning. Fix, ask for all created records with a status.
- [ ] **P8. Calls and emails are apart from forms.** Fault, the CRM looks higher and the tag is blamed. Fix, by route.

## Matching
- [ ] **M1. Matched, missing and extra add up to each side's total.** Fault, records unaccounted for. Fix, check K3 and E3.
- [ ] **M2. Repeats are counted apart from extras.** Fault, one hides the other. Fix, the matcher does this, read both lines.
- [ ] **M3. The missing are split by at least three things.** Payment, device or browser, and day. Fault, one split only. Fix, ask for the columns.
- [ ] **M4. A split is read as a rate, not a count.** Fault, "most missing orders are card" when most orders are card. Fix, missing divided by all, for each group.
- [ ] **M5. Small groups are named as small.** Fault, 2 of 3 called 67 percent. Fix, show the count.
- [ ] **M6. Matched records are compared too.** Value, currency, date. Fault, only the missing are read. Fix, the ten largest differences.
- [ ] **M7. Five of each kind were opened.** Missing, extra, repeated, different value. Fault, conclusions from totals. Fix, read them.
- [ ] **M8. The match was run again after cleaning.** Fault, the first run's figures stay in the report. Fix, one final run, saved with its files.

## Causes
- [ ] **X1. Consent is measured, not assumed.** Fault, the whole remainder is given to it. Fix, the banner's own share, or "not known".
- [ ] **X2. Consent fits the pattern.** It hits all payment methods alike. Fault, named while one method is far worse. Fix, look at that method first.
- [ ] **X3. Lost returns are proven.** Pay by that method and do not come back. Fault, inferred only. Fix, a test order with a yes, or the provider's report.
- [ ] **X4. Repeats have their gap in time read.** Seconds, two tags. Minutes, reload. Days, the mail link. Fault, one fix for all three. Fix, one for each.
- [ ] **X5. Outages are matched to a date.** Fault, "a bug" with no day. Fix, the daily chart and the release log.
- [ ] **X6. Attribution is not blamed for a count.** It moves credit, not orders. Fault, used to explain a total that is off. Fix, use it only for gaps by channel.
- [ ] **X7. Modelled numbers are named.** Fault, estimates compared with a list of real orders. Fix, take the version without them where the tool offers it.
- [ ] **X8. View credit is taken out before comparing platforms.** Fault, a social platform looks twice as good. Fix, click only, same window length.
- [ ] **X9. Each cause has a size and a level of proof.** Tested, seen in the data, or inferred. Fault, a list of possible reasons with no figures. Fix, B1.

## Bridge and record
- [ ] **B1. The bridge starts at the record and ends at the other tool.** Fault, it starts at GA4 and "adds" sales. Fix, turn it round.
- [ ] **B2. Causes do not overlap.** Fault, one order is both a consent loss and a redirect loss. Fix, a rule for the order in which causes are tested.
- [ ] **B3. The remainder has a figure.** Fault, "minor differences". Fix, the number.
- [ ] **B4. The record is named for each number, by a person who may decide it.** Fault, marketing picks the ad platform. Fix, the owner's yes.
- [ ] **B5. The expected share has a band.** Fault, one exact figure that fails next month. Fix, the last three months, give or take a few points.
- [ ] **B6. Reports show the record and use GA4 for shares.** Fault, both totals on one page with no note. Fix, one total, one footnote.
- [ ] **B7. Nobody is paid on a number that is not the record.** Fault, commission from platform counts. Fix, tell the owner.

## By business

| Business | Run first | The usual surprise |
|---|---|---|
| Online store | K1, M3, X4 | One payment method, and repeats that hide it |
| Store with shops | P3, V5, B1 | Till sales sit in the same export |
| Lead generation | P6, P7, K7 | Spam and merges explain more than tracking |
| Subscription software | D2, V5, P1 | Renewals and plan changes counted as sales |
| Marketplace seller | E3, V8, B1 | Payouts compared with orders |
| Travel and bookings | D2, V5, K6 | Booking date against stay date, and changes |
| Agency with many clients | C2, D1, C4 | Time zones and currencies left at the default |

## Clues in ten records
- **All paid the same way.** Redirect.
- **All on one phone system.** A script or an app browser.
- **All within an hour.** Outage or release.
- **All at the start or end of the period.** Time zone.
- **All from known accounts.** Renewals or staff.
- **All with a coupon.** A script that breaks the page, or a value rule.
- **All above a certain size.** Trade orders entered by hand.
- **Nothing in common.** Consent and blockers are now the likely answer.

## A worked value bridge
Figures are illustrative. Store net sales are 48,200. GA4 purchase revenue is 45,980.

| Line | Amount | Proof |
|---|---|---|
| Store net sales | 48,200 | Store report |
| Refunds put back | plus 2,300 | Refund list |
| Phone and trade orders | minus 1,900 | Sales channel column |
| Web orders, gross | 48,600 | Sum |
| Missing from GA4, one payment method | minus 3,150 | 21 orders by id |
| Missing, no pattern | minus 2,430 | 17 orders by id |
| Counted twice | plus 810 | 6 ids |
| Tax included by GA4 only | plus 2,150 | Tested on 10 orders |
| GA4 purchase revenue | 45,980 | Closes, remainder 0 |

The two tools look 5 percent apart and nobody would have asked. Under it, nearly 5,600 of sales are missing and the tax and the repeats hide about half of that. Small gaps are bridged too when the number matters.

## When the exports cannot be matched
1. Compare by day and by type. Say it is an outline.
2. Take one quiet day and match it by hand, by time and value. Twenty orders teach more than a month of totals.
3. Place one test order with a yes and follow it through both.
4. Fix the key, wait a week, then do it properly.
5. Do not give a capture share as a fact. Give a range and why.

## Fix methods, smallest first
1. **Same settings.** Time zone, currency, filters. Change on the first day of a month and note it.
2. **Same definition.** One written sentence, one release, the old and new figures side by side for one period.
3. **Key added.** Order or lead id on the event, as text. Proof, ten matched by hand.
4. **Repeats stopped.** By cause, X4. Proof, zero repeated ids for a week.
5. **Returns caught.** The provider on unwanted referrals now, a server purchase later. Proof, the missing rate for that method falls to the others' level.
6. **Report rebuilt.** Totals from the record, shares from GA4.
7. **Needs approval.** A changed definition in a published report, restated history, any deletion.

## The monthly watch
Same day each month, thirty minutes, one named person.
- Run the matcher on the last full month.
- Write five figures. Matched share, repeats, extras, value difference on matches, remainder.
- Compare with the band. Inside, file it. Outside, split the missing by payment and device the same day.
- Add any release, banner or payment change to the log.

## Words for the owner
- **Normal.** "GA4 sees about 88 of every 100 web orders. The rest are mostly visitors who declined cookies. Use the store for sales, GA4 for where they came from."
- **Fault.** "Orders paid one way are not reaching GA4. Sales are safe. Channel reports have been too low since May for that method."
- **Unclear.** "We can explain 9 of the 14 missing orders. The next step is a test order, which needs your yes."
- **Platform claims.** "The ad platform reports 210 sales. The store has 160 in total. Both follow their own rules. Judge the budget on the store's figure."
