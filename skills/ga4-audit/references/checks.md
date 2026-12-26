# GA4 audit checks

Every check has an id, a severity and four lines. Look, where to look. Good, the value or state wanted. Fault, what counts as a fail. Fix, what a person changes. Record each id as `pass`, `partial`, `fail`, `na` (does not apply to this site) or `unchecked` (applies, no access). The same ids sit in `assets/checks.csv`, which the scoring script reads.

Severity decides the weight. Critical 4, high 3, medium 2, low 1.

Then add the block for the site type from `references/by-site-type.md`.

## Contents
Collection C1 to C10. Configuration F1 to F10. Events E1 to E10. Outcomes and revenue R1 to R10. Traffic sources S1 to S9. Data quality Q1 to Q8. Links and governance G1 to G8.

## Collection
**C1. One install of the tag for each property.** Critical
- Look. Page source and the network tab. Count tag manager snippets, Google tag snippets and plugin tags. Then count `page_view` requests on one load, grouped by `tid`.
- Good. One `page_view` for each `tid` on each load.
- Fault. Two page views for the same `tid`. Two different `tid` values are a fault only when nobody can say why the second exists.
- Fix. Keep the container, remove the theme, plugin or pasted copy. Note the date, page views and engagement change that day.

**C2. The tag is on every template.** Critical
- Look. Load one page of each type. Home, category, product or service, article, landing page builder pages, cart, checkout, confirmation, account, search results, 404, each language.
- Good. A request leaves from every type.
- Fault. Any type silent. Landing pages built in a separate tool are the usual gap.
- Fix. Add the container to that template or tool.

**C3. The right property receives the data.** Critical
- Look. `tid` in the request against the measurement ID in the stream being reported from.
- Good. Same ID on the live site, a different one on staging.
- Fault. The live site sends to an old or agency property, or staging sends to the live one.
- Fix. Correct the ID constant. Give staging its own property.

**C4. Consent is respected and the update arrives.** Critical
- Look. Fresh browser profile. Read `gcs` in the request before a choice, after accept and after reject.
- Good. Denied before a choice where consent is required, granted straight after accept with no reload.
- Fault. Granted before any choice where the business must ask, or still denied after accept.
- Fix. Use `consent-mode`.

**C5. Route changes on a single page app.** High
- Look. Move between three routes without a reload and count `page_view` requests.
- Good. One for each route, with the new address and title.
- Fault. None, two, or one carrying the previous page's title.
- Fix. Choose the history setting in enhanced measurement or a pushed page view, never both.

**C6. The session survives every domain crossed.** Critical where there is more than one domain
- Look. Click from the site to the checkout, booking or account domain. Compare `cid` and `sid` in requests before and after.
- Good. Same values, and the arriving address carries `_gl`.
- Fault. New values, or a redirect that strips `_gl`.
- Fix. Add every domain to the tag's domain list. Make the redirect keep the query string.

**C7. Enhanced measurement matches the site.** Medium
- Look. Stream settings against the events really arriving.
- Good. Site search records terms, scroll and outbound clicks arrive once, form interactions are off unless they were tested.
- Fault. Site search on but no `search_term`, or `form_submit` counts far from real sends.
- Fix. Set the site's own search parameter. Turn off what the plan covers better.

**C8. Collection has no silent days.** High
- Look. Daily events for 13 months, not only the audit period.
- Good. No day at zero and no step that lacks an entry in the change log.
- Fault. Zero days, or a one day step with no explanation.
- Fix. Date the step, match it to a release and annotate. Lost days stay lost.

**C9. Script errors and security policy.** Medium
- Look. Browser console on the main templates.
- Good. No blocked request to the tag's hosts.
- Fault. A content security policy or an optimisation plugin that delays, combines or blocks the tag.
- Fix. Allow the hosts, exclude the tag from delay and combine settings, then retest C1.

**C10. No leftover tags.** Low
- Look. Source and container for retired analytics snippets and unused pixels.
- Good. Every tag has an owner.
- Fault. Old analytics snippets, vendors no longer paid.
- Fix. Pause first, remove after a month.

## Configuration
**F1. Event data retention.** High
- Look. The data retention screen in Admin. Good. The longest setting a standard property offers, 14 months. Fault. Left at 2 months. Fix. Change it today. Explorations cannot recover what has expired, standard reports are not affected.

**F2. Reporting time zone.** High
- Look. Property details beside the time zone printed on a store or CRM report. Then orders by hour for one week, both sides. Good. The time zone the store or CRM reports in. Fault. A different one, which moves evening orders to another day. Fix. Change it at a month end and annotate, because old days are not restated.

**F3. Currency.** High for stores
- Look. Property details, and the currency value on ten recent purchases. Good. The finance currency. Fault. Another currency, or events that send a currency that differs from the price shown. Fix. Correct the property setting and the event value together.

**F4. Internal traffic filter.** High
- Look. The rule that marks office and agency addresses, then the state of the data filter. Good. Rules exist and the filter is Active. Fault. Rules exist but the filter still sits in Testing, which excludes nothing. This is the most common half finished setting. Fix. Check the test dimension for a week, then activate. Filtered data is gone for good.

**F5. Developer traffic.** Low
- Look. Events that carry the debug flag, by day and by country. Good. Debug traffic is excluded or known to be tiny. Fault. A debug flag left on in the live container, so real visits are treated as debug. Fix. Remove the flag from the live tag. Setting it to `false` does not turn it off.

**F6. Domain list.** Critical where there is more than one domain
- Look. The domain list in the tag settings beside the list of domains from the inventory. Good. Every domain in the journey. Fault. Missing booking, payment, help or country domains. Fix. Add them, then rerun C6.

**F7. Unwanted referrals.** Critical where payment or login leaves the site
- Look. Session source for sessions with a purchase or sign up. Good. No payment, bank verification or login provider. Fault. Any of them with revenue. Fix. Add each domain to the list. Past sessions keep the wrong credit.

**F8. Session timeout and engaged session time.** Low
- Look. The session timeout screen and the property change history. Good. Defaults, or a written reason. Fault. Changed with no record, which moves engagement rate for no real cause. Fix. Record or restore.

**F9. Reporting identity and Google Signals.** Medium
- Look. Whether reports show a data threshold notice. Good. A deliberate choice. Fault. Rows withheld on small segments and nobody knows why. Fix. Widen the dates, take demographics and search terms out of the report, or switch to the device based identity for reading. The identity change affects reporting only and can be reversed. Signals itself is not part of the identity, it feeds demographics and ad audiences.

**F10. Attribution model and lookback windows.** Medium
- Look. Attribution settings and their entry in the change history. Good. Chosen and written down, with windows no shorter than the usual buying time. Fault. Changed mid year with no note. Fix. Annotate. A model change alters history in the reports that use it.

## Events and key events
**E1. A written plan exists and matches.** Medium
- Look. Events arriving against the plan. Good. Same list. Fault. Events nobody can explain, or planned events that never arrive. Fix. `measurement-plan`.

**E2. One spelling for each event.** High
- Look. The event list for names that differ only by capitals, hyphens, spaces or a plural. The scan script finds these. Good. None. Fault. `Form_Submit` beside `form_submit`. Fix. Pick one, change the tag, group the old names in reports.

**E3. Google's names used where they fit.** Medium
- Look. The event list beside Google's recommended event names for this kind of site. Good. `purchase`, `generate_lead`, `sign_up` and the store events spelt as Google spells them. Fault. `order_complete`, `signup`. Fix. Rename at the tag and mark the new name as the key event the same day.

**E4. Key events mean money.** Critical
- Look. The key event list with counts. Good. Two to five for most sites, each a result or a qualified step. Fault. `page_view`, `scroll`, `session_start` or any click marked as a key event. Fix. Unmark. Check first whether an ad account imports it.

**E5. Key events fire on success.** Critical
- Look. Send a form with a missing field, then a correct one. Good. Nothing, then one event. Fault. An event on the failed send. Fix. Trigger from the server's confirmation.

**E6. Counting method.** High
- Look. The counting method on each key event, and one double send. Good. Once in a session for leads, every event for orders. Fault. A lead counted twice after a double send. Fix. Change the method on the key event. It applies from that day.

**E7. Parameters arrive filled.** High
- Look. Each planned parameter in the last 28 days. Good. `(not set)` under about 5 percent on events that should carry it. Fault. Empty, `undefined`, `null` or `[object Object]` as text. Fix. Correct the variable or its timing.

**E8. Custom dimensions registered, in use and in scope.** Medium
- Look. The custom definitions list beside the parameters seen in live requests. Good. Every reported parameter is registered with the right scope and unused ones are archived. Fault. Parameters sent for months with no dimension, or slots nearly full. Fix. Register now. Older values do not appear.

**E9. High variety values.** Medium
- Look. Each registered dimension, sorted by number of different values. Good. Dimensions hold a limited list. Fault. A session id, timestamp or full address with its query registered as a dimension, which feeds the `(other)` row. Fix. Stop registering it and read it in the raw export.

**E10. Events made inside GA4.** Medium
- Look. Create event and modify event rules. Good. None, or each listed in the plan. Fault. A rule that copies an event the site already sends, or renames one without a trace. Fix. Move the logic to the container.

## Outcomes and revenue
For a lead site read order as lead and the store as the CRM. Mark R4, R5, R7 and R8 `na`.

**R1. Count against the record.** Critical
- Look. The same 28 days, same time zone, test and cancelled orders out. Good. A steady gap below the record, ideally capturing 85 to 100 percent. Fault. Above the record, or a share that moved by more than about 5 points between months. Fix. `data-reconciliation`.

**R2. Every order has an id.** Critical
- Look. Purchases by transaction id. Read the empty row and the top rows. Good. The store's own order number on every purchase. Fault. Empty, `(not set)` or the same constant on all. Orders that share a constant id can collapse into one. Fix. Map the order number.

**R3. No id is counted twice.** Critical
- Look. Transaction id against event count. Good. One each. Fault. Any id above one. Fix. Block the repeat at source. Check the confirmation page on reload and from the email link.

**R4. Value definition.** High
- Look. Ten orders by id, value in GA4 beside goods, tax, shipping and discount in the store. Good. Written once. Tax, shipping and discount treatment match across GA4 and ad platforms. Fault. An average gap near the tax rate, which is the usual giveaway. Fix. Agree one definition, change on one date.

**R5. Currency on every value.** Critical for stores that sell in several currencies
- Look. Purchases by currency, then the value parameter in one live request. Good. A three letter code in capitals on each purchase. Fault. Missing, so value is dropped or read in the wrong currency. Fix. Send it with the value.

**R6. Value type.** High
- Look. Purchases sorted by value, lowest and highest twenty. Good. A number. Fault. Text with a symbol, or `0` where the value is unknown. Fix. Read it from order data, never from the page.

**R7. Items present and ids stable.** Medium
- Look. One product followed from view to cart to purchase, then found in the feed. Good. The same `item_id` from product view to purchase and in the product feed. Fault. An empty list, or variant ids in one event and parent ids in the next. Fix. Choose one id.

**R8. Refunds.** Medium
- Look. The refund event, then the sentence under the revenue figure in the last report. Good. Sent, or the report says revenue is before refunds. Fault. Neither. Fix. Add the sentence now, the event later.

**R9. Test orders and junk leads.** Medium
- Look. Orders and leads on dates when the site was tested, and the staff list beside CRM leads. Good. Known and excluded. Fault. Test ids or spam leads inside reported totals. Fix. Use a staging property. Filter spam before the event fires.

**R10. Every payment and lead route is covered.** High
- Look. Missing orders by payment method, device and form. Good. An even miss rate. Fault. One route near zero, usually a redirect payment, an embedded form or a chat tool. Fix. Track that route from its own confirmation or from the server.

## Traffic sources
**S1. Unassigned share.** High
- Look. Sessions by default channel group, then source and medium inside Unassigned. Good. Under about 2 percent of sessions. Fault. Above about 5, or rising. Fix. List the source and medium pairs behind it and correct the tags with `utm-tracking`.

**S2. Direct is plausible.** High
- Look. Landing pages inside Direct. Good. Mostly the home page and memorable addresses. Fault. Deep pages with long addresses in Direct, or a jump on one date. Fix. Untagged email, redirects that drop tags, pages without the tag.

**S3. One spelling for each source and medium.** High
- Look. Every source and medium pair, exported, sorted by letter. The scan script finds twins. Good. No pairs that differ by capitals or spaces. Fault. `Email` beside `email`. Fix. A written convention.

**S4. No self referral.** Critical
- Look. Session source, filtered to each of your own domains. Good. Your own domains never appear as a source. Fault. They do. Fix. C2, C6 and F6 in that order.

**S5. No tags on internal links.** High
- Look. Site search for `utm_` in the page source of the home page, menus and banners. Good. None. Fault. Any. Each click overwrites the visit's source. Fix. Replace with a promotion event.

**S6. Paid clicks are recognised.** Critical where ads run
- Look. Ad clicks against paid sessions for the same dates, and paid campaigns by name. Good. Campaign names filled and sessions below clicks by a steady share. Fault. Paid visits sitting in organic or referral. Fix. Auto tagging on, account linked, redirects keep the click id.

**S7. Paid social and email carry tags.** High
- Look. One live ad and one recent send from each platform. Read the address that opens. Good. Every live ad and send has source, medium and campaign. Fault. Paid social inside Organic Social or Referral. Fix. Tag templates in each platform.

**S8. Channel group fits the business.** Low
- Look. Referral sources sorted by sessions, top thirty. Good. Partners, AI assistants and other real channels have a home. Fault. A known channel hides in Referral. Fix. A custom group, the default stays.

**S9. Search Console agrees in direction.** Medium
- Look. Search Console clicks and organic sessions by month, on one chart for shape only. Good. Clicks and organic sessions move together month by month. Fault. One moves and the other does not. Fix. Date the split and check consent and tag changes.

## Data quality
**Q1. No personal data.** Critical
- Look. Page addresses, page titles, search terms, event parameters and user ids for emails, phones, names, tokens. The scan script flags email and phone shapes in page paths. Good. None. Fault. Any. Fix. Stop it at the source first, turn on redaction in the stream second, then ask the owner about a deletion request. Tell the owner the same day.

**Q2. Bot and junk spikes.** Medium
- Look. City, screen size, browser version and landing page for sessions with no engagement. Good. No single city or size stands out. Fault. A cluster with near zero engagement. Fix. Exclude it in reports, block it at the site's firewall if heavy.

**Q3. Hostname list.** High
- Look. Events by hostname, every row. Good. Only domains the business owns. Fault. Staging, preview, translate or copied sites. Fix. Fire only on approved hosts.

**Q4. The `(other)` row.** Medium
- Look. The bottom of the pages report and of any report with a custom dimension. Good. Absent in the reports people use. Fault. Present. Fix. Strip needless query parameters, fewer high variety dimensions, use the raw export for detail.

**Q5. The `(not set)` landing page.** Medium
- Look. Sessions by landing page, the `(not set)` row, split by device and source. Good. A small share. Fault. More than about 5 percent. Fix. Events are arriving in sessions with no page view. Check tag order and server events without a session id.

**Q6. Engagement rate is believable.** Critical
- Look. Engagement rate by channel, by device and by day. Good. Usually between 40 and 80 percent, differing by channel. Fault. Above about 95 percent everywhere, a sign of double page views or a key event on every visit. Below about 15 percent, a sign of bots or a missing engagement signal. Fix. C1, then E4.

**Q7. Page addresses are clean.** Low
- Look. The top fifty pages, sorted by letter. Good. One row for one page. Fault. The same page split by slash, capitals or query parameters. Fix. Normalise at the tag or with redirects.

**Q8. Sampling and thresholds are noticed.** Medium
- Look. The data quality icon on each report that people quote. Good. Any report used in decisions shows full data, or the caveat is written on it. Fault. Sampled explorations quoted as exact. Fix. Shorter ranges, standard reports or the raw export.

## Links and governance
**G1. Ownership.** High. Look. The access list at account level, not only at property level. Good. The business holds an administrator login on a company address, ideally two people. Fault. Only an agency or a former employee does. Fix. Add the owner first, then remove others with the owner's yes.

**G2. Access list.** High. Look. Users and groups at account and property level, beside the staff list. Good. Each person known, lowest role that works. Fault. Leavers or shared logins. Fix. A list for the owner to approve. The audit removes nobody.

**G3. Ads link.** Medium. Look. The ads link in Admin beside the account number that spends the money. Good. The right account linked, once. Fault. Missing, or an old agency account. Fix. Link or unlink with approval.

**G4. Search Console link.** Low. Look. The link in Admin, then the report menu as a normal user sees it. Good. Linked and its reports published in the menu. Fault. Linked but hidden. Fix. Publish the collection.

**G5. Raw export.** Medium. Look. The link in Admin, then the date of the newest table in the dataset. Good. BigQuery linked, with recent tables. Fault. Not linked, or tables stopped when billing or a quota failed. Fix. Link today. It never fills in the past.

**G6. Change log.** Medium. Look. Annotations, the change history and any shared sheet. Good. Annotations or a sheet with dates. Fault. None. Fix. Start with every date found in this audit.

**G7. Container access and version notes.** Medium. Look. Container users and the last ten versions. Good. Named versions, few people able to publish. Fault. Many publishers and blank notes. Fix. `gtm-setup`.

**G8. Ad platforms and the audit agree on the outcome.** High. Look. The primary actions in each ad account beside the results of E4, E5 and R3. Good. The key event an ad account bids on is one this audit passed. Fault. Bidding on an event that failed E4, E5 or R3. Fix. `conversion-tracking`, before the next budget change.
