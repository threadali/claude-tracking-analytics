# Extra checks by site type, and how to take the readings

The 65 checks in `references/checks.md` run on every site. Add the block below that fits. Each line names the scored check it belongs to in brackets. Record the finding there, and let the worse result stand. The score keeps the same 65 ids, so two audits stay comparable.

A site can be two types. A software company with a blog and a demo form runs the lead, software and publisher blocks.

## Contents
Lead generation L1 to L10. Online store O1 to O12. Subscription software A1 to A8. Publisher P1 to P7. Bookings B1 to B7. Several countries or brands M1 to M7. The readings. Patterns that name the cause. Fix methods, smallest first.

## Lead generation
- [ ] **L1. Every way to become a lead is on one list (R10).** Walk the site and write down forms, phone links, chat, booking tools, email links and messaging buttons. Fault, a route in use that sends nothing. Fix, one success event for each route, with a value that says which route.
- [ ] **L2. The failed send stays silent (E5).** Send with a missing field, a wrong email shape and an unticked consent box. Fault, a lead event on any of the three. Fix, fire from the server's yes.
- [ ] **L3. One event name, one name for each form (E7).** Fault, eight event names for eight forms, or one name with no way to tell the forms apart. Fix, `generate_lead` everywhere with `form_name` filled.
- [ ] **L4. Phone taps are not sold as calls (E4).** Compare taps with the phone log for the same week. Fault, `phone_click` marked as a key event and reported as leads. Fix, unmark it, or count answered calls from the phone system.
- [ ] **L5. The CRM and GA4 mean the same thing by lead (R1).** Fault, the CRM merges repeat senders and GA4 does not, or the CRM also holds leads typed in by sales. Fix, compare only web leads, before merging, and write that down.
- [ ] **L6. Spam has a known size (R9).** Read twenty recent leads in the CRM beside their arrival times. Fault, bursts within seconds, one repeated message, nonsense names. Fix, block at the form, then drop the event for rejected sends.
- [ ] **L7. Job seekers, suppliers and existing customers are apart (E4).** Fault, the contact form counts all of them as leads. Fix, a reason field with a short list, sent as a parameter.
- [ ] **L8. Lead value is honest (R4).** Fault, every lead carries the same large figure nobody can explain. Fix, an agreed value for each type, or no value.
- [ ] **L9. Source survives to the CRM (S6, S7).** Open five CRM records from ads. Fault, the source field reads "website" on all. Fix, hidden fields filled from the landing address.
- [ ] **L10. Several step forms show where people stop (E1).** Fault, only the final send is known. Fix, one step event with a step number, not marked as a key event.

## Online store
- [ ] **O1. Purchase fires once for each order through every payment method (R3, R10).** Compare orders by payment method in both systems. Fault, redirect or pay later methods near zero. Fix, confirm on the server, or the platform's own event route.
- [ ] **O2. The confirmation page is safe to reopen (R3).** Open it again from the email, from history and on a second device. Fault, a new purchase with the old id. Fix, a printed once flag kept by the store.
- [ ] **O3. Value equals the agreed definition on five order shapes (R4).** Plain, with a discount code, with paid shipping, with a gift card, with several items. Fault, any of the five differs from the written rule. Fix, read each part from the order, not from the cart page.
- [ ] **O4. Item price times quantity adds up to the order's goods total (R4, R7).** Fault, the line total sent as the unit price. Fix, send the unit price and the quantity.
- [ ] **O5. The store events arrive in a believable order (E1).** Product views above add to cart, add to cart above checkout, checkout above purchase. Fault, a later step larger than an earlier one. Fix, find the step that is missing on a template, usually quick add or the cart drawer.
- [ ] **O6. Quick add, cart drawer and buy now are covered (C2).** Fault, only the product page button counts. Fix, trigger from the cart's own response.
- [ ] **O7. Item ids match the product feed (R7).** Take ten ids from GA4 and find them in the feed. Fault, a parent id on one side and a variant on the other. Fix, one id rule.
- [ ] **O8. Refunds and cancellations are known (R8).** Fault, the report calls it revenue and finance calls it something smaller. Fix, name it "before refunds" today.
- [ ] **O9. Orders the site never saw are left out of the record (R1).** Phone, shop, marketplace, draft, subscription renewal and wholesale orders. Fault, a 40 percent "gap" that is really another sales channel. Fix, filter the record to online checkout.
- [ ] **O10. Zero value orders are explained (R6).** Free samples, full gift card payment, replacements. Fault, zeros that are failed values. Fix, separate the two by order id.
- [ ] **O11. Test payments never reach the live property (R9).** Fault, orders with the payment tool's test mode in the totals. Fix, test in the staging property.
- [ ] **O12. Out of stock pages are visible (E1).** Fault, a product's falling conversion is read as a page fault while it was sold out. Fix, send stock state as an item or event value.

## Subscription software
- [ ] **A1. Visitors and users are apart (Q6).** Fault, daily users of the signed in product inside the marketing site's sessions. Fix, a separate property, or a login state on every event and a filter in reports.
- [ ] **A2. Sign up means an account exists (E5).** Fault, the event fires on the button or before the email is confirmed, with no note of which. Fix, fire when the account is made and name the rule.
- [ ] **A3. Sign up through another provider is counted (F7, R10).** Try each sign in button. Fault, new accounts through one provider missing, or that provider shown as a source. Fix, the event on return, the provider on the unwanted referrals list.
- [ ] **A4. New accounts and returning log ins differ (E5).** Fault, `sign_up` fires each time someone uses the provider button. Fix, the server says new or existing.
- [ ] **A5. The first payment is recorded somewhere (R1).** Fault, the trial is the last known step. Fix, send it from the billing system or read it from the CRM, and say which.
- [ ] **A6. Renewals do not count as new sales (R9).** Fault, recurring charges land as `purchase` with Direct as the source. Fix, another event name or leave them out.
- [ ] **A7. The user id is meaningless outside your database (Q1).** Fault, an email or a login name. Fix, an internal key.
- [ ] **A8. Invited team members are apart from self made accounts (E7).** Fault, one large customer inviting fifty people looks like a campaign win. Fix, a parameter for how the account began.

## Publisher
- [ ] **P1. One view for each article opened (C1, C5).** Test endless scroll, galleries and paged articles. Fault, a view for each slide, or none for the second article in an endless page. Fix, one rule, written down, applied everywhere.
- [ ] **P2. Automatic refresh is not reading (Q6).** Leave a page open and still for ten minutes. Fault, repeated page views. Fix, stop the view event on timed refresh.
- [ ] **P3. Author, section and publish date arrive (E7).** Fault, reports by address only. Fix, three event parameters from the publishing system.
- [ ] **P4. Copies of articles are told apart (Q3).** Fast mobile versions, app views, partner sites. Fault, the same article counted under two hosts with nobody aware. Fix, list the hosts and group them.
- [ ] **P5. Subscriber and guest are apart (E7).** Fault, conversion rate worked out over people who already pay. Fix, a member state on every event.
- [ ] **P6. Newsletter visits are tagged (S7).** Fault, Direct jumps on every send day. Fix, tags in the template.
- [ ] **P7. Paywall steps are events (E1).** Shown, plan chosen, paid. Fault, only the payment is known. Fix, three events, one key event.

## Bookings
- [ ] **B1. The vendor lets your tag run (C6).** Ask or read its help pages before judging. Fault, a journey that ends at the vendor's door. Fix, the vendor's own integration, a webhook, or count bookings from its export.
- [ ] **B2. The confirmation is a booking, not a request (E5).** Fault, requests that the business later declines counted as sales. Fix, two events, the confirmed one as the key event.
- [ ] **B3. Value is what the business keeps (R4).** Deposit, full price or commission. Fault, a mix by form. Fix, one definition.
- [ ] **B4. Cancelled and moved bookings are handled (R8, R3).** Move a test booking to another date. Fault, a second booking event. Fix, keep the booking number the same.
- [ ] **B5. Booking date and stay date are not mixed (F2).** Fault, the record counts by arrival and GA4 by booking day. Fix, compare by booking day.
- [ ] **B6. The widget in a frame reports back (C6).** Fault, a frame with its own session or none. Fix, a message to the parent page.
- [ ] **B7. Bookings through agents and marketplaces are left out of the record (R1).** Fault, a gap against the record that is really another sales route. Fix, filter to the site's own channel.

## Several countries or brands
- [ ] **M1. One table of hosts, languages, ids and currencies (C3, Q3).** Build it from the live sites. Fault, a country site that sends to another country's stream without intent. Fix, correct the constant.
- [ ] **M2. The language switch keeps the visit (C6).** Fault, a new session with your other domain as the source. Fix, the domain list.
- [ ] **M3. The country redirect keeps the query string (S6).** Open a tagged address through each country's redirect. Fault, tags or the click id gone. Fix, pass the full query on.
- [ ] **M4. Currency follows the price shown (R5).** Place the same item in two countries' carts. Fault, one code for both. Fix, currency from the order.
- [ ] **M5. Translated paths do not break triggers (C2, E5).** Fault, a thank you page trigger that knows only the English path. Fix, a page type value in place of the path.
- [ ] **M6. Consent rules differ on purpose (C4).** Fault, one country's setting copied everywhere, or a region with no default. Fix, a list of regions agreed with the person who owns privacy.
- [ ] **M7. Midnight is explained (F2).** One property has one time zone. Fault, a far country's day looks split. Fix, a note on that country's report.

## The readings
Take these in this order. Each is one exploration or report, and each settles several checks at once.

1. **Host by event name, count of events.** Settles C3, Q3, M1. Read the smallest hosts too.
2. **Date by event count and by sessions, 13 months.** Divide one by the other. A step in the ratio with level sessions is a tag change, not a change in visitors. Settles C1, C8.
3. **Landing page by sessions and engaged sessions.** Sort by sessions, then read the `(not set)` row. Settles Q5, Q6.
4. **Session source and medium by sessions and key events.** Export every row, not the first ten. The faults live in the tail. Settles S1, S3, S4, F7.
5. **Key event by page.** A lead event on a page with no form is a wrong trigger. Settles E4, E5.
6. **Transaction id by purchase count, sorted down.** Anything above one is a repeat. The empty row is R2.
7. **Transaction id by value and currency, beside the store export.** Read twenty rows by eye before matching by script.
8. **Browser and device by sessions and key events.** One browser with traffic and no key events is a script error there. Settles C9, R10.
9. **City and screen size by sessions and engagement.** Settles Q2.
10. **Page title, filtered to anything with an at sign or a greeting.** Settles Q1. Then the same for page address and search term.
11. **First seen date of each event.** A name that starts on the day another ends was renamed. Settles E2 and year on year.
12. **Hour of day for one normal week, GA4 beside the store.** The same curve moved sideways is a time zone fault. Settles F2.

When an exploration shows fewer months than the standard report, retention is the reason. When it hides rows, settle F9 before drawing a conclusion from what is left.

## Patterns that name the cause

| Pattern | Most likely | Prove it by |
|---|---|---|
| Views double, sessions level, engagement near 100 percent | Second install | Two requests with one `tid` on one load |
| Sessions up, users level, own domain as a source | Broken domain hand over | `sid` changes at the border |
| Direct up, one channel down by the same amount | Tags lost on that channel | Open its real link and read the first request |
| All channels down by a similar share on one day | Tag, banner or a filter | Compare with server logs or orders |
| Leads up, CRM level | Trigger fires on failure or twice | Failed send test |
| Revenue level, orders up | Zero values or a changed definition | Orders by value, sorted up |
| One country at zero | Redirect, path or constant | M1 and M5 |
| New users up, returning users down from one date | Cookie life or consent change | Banner and tag settings on that date |

## Fix methods, smallest first
Each line names what to change and how to know it worked.

1. **Unwanted referral.** Add the provider's domain in the tag settings. Works when a test in a new browser profile keeps its first source. The old row fades over the lookback window.
2. **Retention.** Choose the longest value offered. Works when the setting reads back.
3. **Weak key event.** Unmark after asking whether an ad account uses it. Works when the key event count falls to the real result.
4. **Second install.** Turn off one source, never both. Works when one load gives one view.
5. **Twin event names.** Change the tag that sends the rarer spelling. Works when the old name stops the next day.
6. **Tags lost in a redirect.** Pass the full query string on. Works when the final address still holds it.
7. **Personal data in addresses.** Send form values in the request body or replace the value before the tag reads the address. Works when a test address arrives clean.
8. **Domain hand over.** Add the domain, then test the real button. Works when `cid` and `sid` match on both sides.
9. **Repeat purchase.** Printed once flag in the store. Works when a reopened confirmation page sends nothing.
10. **Event on failure.** Move the trigger to the server's yes. Works when the failed send is silent.

Allow two full days between collection fixes. Put the date and the expected direction in the change log before making the change, so the result can prove you wrong.
