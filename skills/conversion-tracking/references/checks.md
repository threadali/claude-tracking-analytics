# Conversion tracking checks

Run these for an audit, and again after a build. Record each id as `pass`, `partial`, `fail`, `na` or `unchecked`, for each platform. Every line gives the check, the fault and the fix. Read settings in the account itself, since names and defaults move.

## Contents
Goals G1 to G10. Firing T1 to T11. Value and identity V1 to V9. Repeat counting D1 to D8. Click ids K1 to K8. Match data and consent M1 to M8. Offline outcomes O1 to O9. Reporting R1 to R7. By business. Tests to run. Fix methods.

## Goals
- [ ] **G1. One primary for each outcome on each platform.** Fault, two or more, or none. Fix, keep the one that fires on success and carries value, set the rest to observe only.
- [ ] **G2. The primary is a result.** Fault, a click, a page view, a time on site or a form opened. Fix, move bidding to the order or the accepted lead.
- [ ] **G3. Campaign goals match the account's.** Open each campaign's own goal setting. Fault, one campaign still bids on a retired action. Fix, list every override, then remove or justify it.
- [ ] **G4. Actions nobody chose are found.** Look for ones made by an app, a template, a linked property or automatic detection. Fault, any that count toward the reported total. Fix, observe only.
- [ ] **G5. Old actions are out of the goal.** Sort by last recorded date. Fault, silent actions still marked primary. Fix, observe only, then archive with a yes.
- [ ] **G6. The category tells the truth.** Fault, a newsletter sign up filed as a purchase. Fix, correct it, since reports group by it.
- [ ] **G7. There is enough signal to learn from.** Count primaries for each campaign over the platform's usual learning period and compare with its current guidance. Fault, a handful a month. Fix, combine campaigns first, move one step earlier in the funnel second.
- [ ] **G8. New and existing customers are told apart where it matters.** Fault, a brand campaign praised for sales to regular buyers. Fix, send the customer state from the order.
- [ ] **G9. Shared accounts are mapped.** Fault, conversions defined in a manager or partner account that nobody here controls. Fix, write down the owner, agree who may change them.
- [ ] **G10. Every action has an owner, a purpose and a start date in the sheet.** Fault, "ask the last agency". Fix, fill it or pause it.

## Firing
- [ ] **T1. The event waits for the server's yes.** Send with a missing field and with a declined payment. Fault, an event. Fix, the success trigger in `gtm-setup`.
- [ ] **T2. One base tag for each platform on each page.** Search the source, the container and the store's apps for the platform's id. Fault, two loads. Fix, keep one.
- [ ] **T3. The base tag loads before the event.** Fault, the money event is called while the tag is still loading, so slow phones lose it. Fix, sequence them in the container.
- [ ] **T4. The success page stays long enough.** Fault, an instant redirect to another site cuts the request off. Fix, send from the server, or before the redirect with a callback.
- [ ] **T5. Every template and device is covered.** Fault, the phone menu, the sticky button or a landing page tool has its own form with no tag. Fix, the same event from each.
- [ ] **T6. Every payment method is covered.** Compare platform conversions by order id with the store by payment method. Fault, one method missing. Fix, server event or return page tracking.
- [ ] **T7. The trigger is not a loose address match.** Fault, "contains thank" also matches a blog post. Fix, equals, or a page type value.
- [ ] **T8. Embedded forms and calendars report success.** Fault, the frame keeps it to itself. Fix, the vendor's callback or webhook.
- [ ] **T9. The id is the live one.** Fault, a test pixel on the live site, or the live pixel on staging. Fix, a host lookup in the container.
- [ ] **T10. Nothing blocks the request.** Read the console on the success page. Fault, a security policy or a script delay plugin. Fix, allow or exclude it.
- [ ] **T11. Automatic events are a decision.** Fault, the pixel guesses a "lead" from button text. Fix, turn the detection off once your own events are proven.

## Value and identity
- [ ] **V1. Value is the real order's.** Fault, a constant left from setup, such as 1. Fix, map the order total.
- [ ] **V2. One definition across platforms.** Tax, shipping, discounts. Fault, return on spend compared between platforms on different sums. Fix, one written rule.
- [ ] **V3. Value is a number.** Fault, a currency sign, a comma or text. Fix, a plain number with a point.
- [ ] **V4. Currency travels with value.** Fault, the account's own currency is assumed for foreign orders. Fix, a three letter code from the order.
- [ ] **V5. No value beats a false one.** Fault, 0 or a default sent when the real one is unknown. Fix, leave it out and find out why.
- [ ] **V6. The order or lead id is on every event.** Fault, empty, or a time stamp made in the browser. Fix, the backend's id.
- [ ] **V7. Product ids equal the catalogue's.** Take ten events and look the ids up. Fault, variant on one side, parent on the other. Fix, one rule.
- [ ] **V8. Lead values rest on a sum with a date.** Fault, a round number nobody can explain. Fix, sale value times close rate, by lead type.
- [ ] **V9. Margin is considered.** Fault, bidding chases large orders that earn little. Fix, send profit or a margin band as the value, only after the revenue figure is proven, and rename it in reports.

## Repeat counting
- [ ] **D1. Reload adds nothing.** Fault, the count rises. Fix, a printed once flag, plus the order id. The id alone is enough for Google Ads and not for Meta.
- [ ] **D2. The email's order link adds nothing.** Open it a day later on another device. Fault, a second sale with the old order id. Fix, as D1, held in the store.
- [ ] **D3. Browser and server copies share one id.** Read both. Fault, the two sides each make their own. Fix, make it once and pass it to the other side.
- [ ] **D4. Browser and server copies share one event name.** Fault, `Purchase` beside `purchase` or `CompletePayment`. Fix, one spelling.
- [ ] **D5. Only one side sends each server event.** Fault, the store app and a server container both send it. Fix, choose one.
- [ ] **D6. The import and the tag are not both primary.** Fault, one order shown as two. Fix, G1.
- [ ] **D7. A double click is one lead.** Press send three times fast. Fault, two or three leads a second apart. Fix, disable the button after the first press and count one for each click on the ad.
- [ ] **D8. One person on several forms is handled.** Fault, a brochure, then a demo, then a call, sold as three customers. Fix, count one for each ad click for leads, settle the rest in the CRM.

## Click ids
- [ ] **K1. The id reaches the page.** Click a real ad, or add a made up id to the final address. Fault, a redirect removes it. Fix, pass the query string on.
- [ ] **K2. It is saved at landing.** Move two pages on, then open the form. Fault, the hidden field is empty. Fix, save on the first page, subject to consent.
- [ ] **K3. Each platform has its own field.** Fault, one "click id" field overwritten by the latest visit. Fix, one for each, with the time.
- [ ] **K4. The CRM keeps it whole.** Fault, a short field cuts long ids, or a cleaner changes capitals. Fix, a longer plain text field.
- [ ] **K5. Every route carries it.** Forms, chat, booking tool, checkout. Fault, chat leads have none. Fix, pass it into the tool's custom field.
- [ ] **K6. Lead merges keep the first and the latest.** Fault, merging duplicates in the CRM drops the id. Fix, two fields.
- [ ] **K7. Cross domain journeys keep it.** Fault, lost at the booking domain. Fix, link settings, then K2 on the second domain.
- [ ] **K8. Coverage is measured.** Share of ad leads with an id, each month. Ideally 70 percent or more. Fault, a fall on one date. Fix, find the release.

## Match data and consent
- [ ] **M1. Reject stops the tag.** Fresh profile, press reject, convert. Fault, a request with contact data or a cookie id. Fix, the consent requirement on the tag.
- [ ] **M2. The server copy obeys the same choice.** Fault, the browser is silent and the server still sends. Fix, store the choice on the order and read it before sending.
- [ ] **M3. Fields are cleaned before hashing.** Trimmed, lowercase, phone in international form. Fault, `Jane@Example.com ` and `jane@example.com` give two hashes. Fix, clean, then hash.
- [ ] **M4. Hashed once.** Fault, the site hashes and the tag hashes again. Fix, one side only.
- [ ] **M5. Empty stays empty.** Fault, the same hash on many rows. Sort hashes by count to find it. Fix, leave the field out.
- [ ] **M6. No plain contact data in addresses, parameters or labels.** Fault, an email in the success page address, which every tag then reads. Fix, remove it from the address.
- [ ] **M7. Sensitive outcomes are held back.** Health, money trouble, children, legal help. Fault, an event name or page title that tells the platform why someone asked. Fix, a neutral name and a decision by the privacy owner before anything is sent.
- [ ] **M8. The platform's data terms are accepted by the right person.** Fault, an agency accepted for the business. Fix, the owner does it.

## Offline outcomes
- [ ] **O1. The stage means the same to sales and marketing.** Fault, "qualified" depends on who picked up. Fix, a written rule with three conditions at most.
- [ ] **O2. The stage is set in time.** Days from lead to stage. Fault, longer than the platform will accept. Fix, send an earlier stage.
- [ ] **O3. Time carries its zone.** Fault, the conversion appears before the click. Fix, the zone in the file.
- [ ] **O4. Each row has a unique id.** Fault, a second upload doubles the month. Fix, record id plus stage.
- [ ] **O5. The upload runs without a person.** Fault, someone's holiday is a gap in the signal. Fix, a schedule and an alert on zero rows.
- [ ] **O6. Rejected rows are read.** Fault, half refused for weeks. Fix, open the result file each time and log the share.
- [ ] **O7. Lost and refunded deals are corrected.** Fault, value stays after the refund. Fix, the platform's adjustment route, if it has one.
- [ ] **O8. The website lead and the offline stage are not both primary.** Fault, one customer counted at both stages, so bidding values the lead twice. Fix, choose one, on a planned date.
- [ ] **O9. Only consented people are in the file.** Fault, everyone in the CRM is uploaded. Fix, filter on the stored choice.

## Reporting
- [ ] **R1. Window, count setting and time zone are printed beside every number.** Fault, two platforms compared on different windows. Fix, a line under the table.
- [ ] **R2. View through results stand apart.** Fault, mixed into the total. Fix, a separate column.
- [ ] **R3. Modelled results are named.** Fault, read as counted sales. Fix, say "includes estimates by the platform".
- [ ] **R4. Click date and sale date are not mixed.** Fault, last week looks poor each Monday. Fix, compare after the usual buying time.
- [ ] **R5. Platform totals are never added together.** Fault, a sum larger than all the orders the business took. Fix, the backend total beside each claim.
- [ ] **R6. The share against the backend is tracked weekly.** Fault, a move of more than about 10 points with no change logged. Fix, the two ladders in the skill.
- [ ] **R7. Changes are on the chart.** Fault, a new primary read as growth. Fix, a dated note.

## By business

| Business | Run first | The usual surprise |
|---|---|---|
| Online store | G1, D1, D3, T6, V7 | The store app and the container both send the purchase |
| Lead form, quick sale | T1, T7, D7, V8 | The event fires when the form opens |
| Lead form, long sale | K1 to K6, O1 to O6 | The id reaches the form and dies in the CRM |
| Calls | G2, G4, R2 | Taps on a number counted as calls, on desktop too |
| Subscription software | T1, G8, O2, V9 | Log ins through a sign in provider counted as sign ups |
| Booking tool | T8, K7, D2 | The vendor sends its own copy to the pixel |
| Several countries | V4, T7, T9, R1 | One currency assumed for all |
| Health, money or legal help | M1, M6, M7 | The page title gives the reason for the visit |

## Tests to run
Write the time, the browser and the id used beside each. Ask before the first one that reaches staff or takes money.

1. **Failed send.** Missing field. Nothing leaves.
2. **Good send, consent given.** One event for each platform, with value, currency and id.
3. **Good send, consent refused.** Nothing leaves for tags that need consent.
4. **Three fast clicks.** One lead.
5. **Reload, back, close and reopen.** No new event.
6. **Arrive with made up ids.** `?gclid=test123&fbclid=test456`. Move two pages, send, find both in the backend. Remove the record afterwards with a yes.
7. **Phone width and a second browser.** The same result.
8. **Each payment or lead route once.**
9. **The email link the next day.** No new event.
10. **The platform's test tool.** Seen once, copies merged.

Cancel and refund any test order the same day, and add its id to the list of ids to leave out.

## Fix methods, smallest first
1. **Duplicate primary.** Change the weaker action to observe only. Leave it running for a month, so the two can be compared. Proof, reported conversions fall to one for each order.
2. **Count setting.** One for leads, every for orders. It applies from that day. Proof, the double send test.
3. **Click goal.** Create the success action first, let it record for one or two weeks, then swap which is primary. Swapping to an empty action leaves bidding blind.
4. **Missing value.** Map value, currency and id together, in one version. Proof, three real orders matched by hand.
5. **Lost click id.** Fix the redirect, then the saving, then the field, in that order, since each hides the next.
6. **Two copies that do not merge.** Print the id in the page once, let the browser tag read it, and store it on the order for the server. Proof, the test tool shows one result from two sources.
7. **Late signal.** Move to an earlier stage that predicts sales. Check the link on past leads before choosing it.
8. **Needs approval.** Change of primary, upload of customer data, removal of a pixel, profit as value.

**Swap day plan for a new primary.** Pick a quiet week. Write down budgets, targets and the last four weeks of results. Change the primary, and adjust any cost target if the new action is rarer or dearer than the old. Touch nothing else until a full buying cycle has passed. Keep the way back written, with the setting to restore.
