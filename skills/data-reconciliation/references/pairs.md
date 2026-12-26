# Pair by pair

For each pair, line up the definitions, run the tests in order, then read the result. Capture share means the smaller tool's matched records divided by the record.

## GA4 against the store
**Line up.** Same dates and time zone. Order date against payment date. Web orders only. Test, draft, cancelled and zero value orders out of both.
1. Export order id, date and time, total, tax, shipping, discount, currency, payment method, sales channel and status.
2. Export transaction id, event count and value from GA4. Use an exploration or the raw export, one row for each id.
3. Clean the ids. Strip `#`, spaces and leading zeros the same way on both sides.
4. Run the matcher by payment method. Then again by device, browser, country and sales channel, if exported.
5. Read the misses.

| Misses gather in | Cause to test |
|---|---|
| One payment method | Buyers do not return from the provider |
| One browser | Script support or a blocking feature |
| One country | Consent rules or a language version without the tag |
| One hour range at the edge of the period | Time zone |
| One sales channel | Orders that never touched the site, such as marketplace, phone or draft orders |
| Repeat orders by known accounts | Subscriptions renewing on the server |
| Nowhere in particular | Consent and blockers. Compare with the banner's decline share |

## GA4 against the CRM, for leads
**Line up.** Lead created date. New leads or all submissions. Duplicates merged or not. Spam and tests.
1. Pass a lead id into the form event so both sides share a key. Without one, match on the minute of arrival and the form name.
2. Count CRM leads by route. Form, phone, chat, email, import, sales person.
3. Compare forms with forms only.
4. Look at rejected and merged leads. They exist in GA4 and not in the CRM total.

## Google Ads against GA4
**Line up.** Conversion date. Google Ads normally dates to the click, GA4 to the event. Compare on the ads side by conversion time where that column is offered.
1. Same action. One primary, one key event, same trigger.
2. Same counting. Every or one, every event or once in a session.
3. Cross device and view conversions apart from click ones.
4. Attribution. Ads credits its own clicks inside its window. GA4 shares credit over all channels.
5. A period that ended a full window ago. Recent days are still filling.

## Meta or another social platform against GA4
1. Write the click and view window beside the number. Ask for the click only figure.
2. Check the browser and server copies merge.
3. Check the campaign tags. Untagged paid social hides in Referral or Organic Social.
4. Expect visits from inside the app to look like new people in GA4 when they later buy in a normal browser.
5. Do not try to make the two equal. Explain the direction and watch the ratio.

## Ad clicks against sessions
1. Clicks counted on the same campaign and network. Some click totals include taps that never open the site.
2. Load speed on a phone. People leave before the tag runs.
3. Tags or click ids lost in a redirect. Paid sessions then sit in another channel.
4. Consent. Denied visits do not make a normal session.
5. Sessions far above clicks. A tagged link used elsewhere, or an internal link carrying ad tags.
- Ideally sessions are 70 to 95 percent of clicks. Lower deserves a look at speed and consent before anything else.

## Search Console against GA4 organic
1. Google only against all search engines. Filter GA4 to google / organic.
2. Search Console days follow Pacific time by default in the daily reports. Compare weeks or months, not single days.
3. Same property coverage. Domain property against one host.
4. Clicks to files and images open nothing with a tag.
5. Judge the trend. The ratio between the two should be steady month by month.

## GA4 screen against BigQuery
1. Same time zone field, `event_date`.
2. Session counted from person id joined to session id.
3. Same scope of source.
4. Modelled data and estimated user counts exist only on the screen.
5. Wait three days before comparing a day.
6. Look for a daily limit or a stopped export if whole hours are missing.

## Two dashboards from one source
1. Refresh time of each.
2. Filters that travel with a copy, such as a country or a device.
3. Metric with the same label and a different formula. Conversion rate for each session or for each user.
4. Blended tables that multiply rows. If a total grows when a field is added, the join is wrong.

## When no id is available
Compare by day, then by hour, then by type. A steady shortfall each day points to consent and blockers. Whole days missing point to a fault. A surplus on some days points to repeats. State that the explanation is an outline.
