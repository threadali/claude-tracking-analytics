# Server side tracking checks

`references/build.md` says how to build. These lines are for the decision before it, for signing it off, and for judging one that somebody else built. Record each id as `pass`, `fail`, `na` or `unchecked`, with the event, the request or the bill seen.

## Contents
Reason R1 to R7. Entry E1 to E6. Host and address H1 to H8. Web side W1 to W7. Server side S1 to S9. Ids I1 to I8. Match data and consent M1 to M8. Backend events B1 to B7. Proof P1 to P7. Running U1 to U8. By route. Taking over a container. When something looks wrong. Fix methods. The way back. Questions for a vendor.

## Reason
- [ ] **R1. The gap is measured.** Two full weeks of platform, GA4 and backend counts. Fault, "everyone is doing it". Fix, measure first.
- [ ] **R2. The gap is split.** Declined, redirect, blocked, broken. Fault, all of it is put down to blockers. Fix, by payment method, device and browser.
- [ ] **R3. The part that can come back is stated.** Fault, the whole gap is promised. Fix, take off those who declined.
- [ ] **R4. Somebody will use the better signal.** Fault, no bidding on conversions. Fix, say it is for reports only.
- [ ] **R5. The smaller answer was tried on paper.** Fault, a container for one lost payment method. Fix, one backend event.
- [ ] **R6. All costs are in.** Host, set up, monthly hours, a second environment for tests. Fault, host only. Fix, a year's total beside the gain.
- [ ] **R7. It is not meant to get round a refusal.** Fault, the brief says "track those who reject". Fix, say no, and offer better consented data.

## Entry
- [ ] **E1. The browser set up passes its own judgement.** Fault, events on clicks. Fix, `gtm-setup` first.
- [ ] **E2. Consent passes its tests.** Fault, unknown. Fix, `consent-mode` first.
- [ ] **E3. One primary for each outcome.** Fault, an import and a tag both count. Fix, `conversion-tracking` first.
- [ ] **E4. All present server senders are listed.** Store apps, CRM links, a past agency's container. Fault, a second sender turns up after launch. Fix, ask each platform's test tool which sources it receives.
- [ ] **E5. Someone can change DNS and someone can roll back.** Fault, waiting for an unknown admin. Fix, names and hours before the date.
- [ ] **E6. The calendar is clear.** Fault, launch in a sale week. Fix, a quiet fortnight.

## Host and address
- [ ] **H1. The account belongs to the business.** Fault, in the agency's name. Fix, move it before launch.
- [ ] **H2. The region of the servers was a decision.** Fault, the default. Fix, ask the privacy owner.
- [ ] **H3. The address is under the site's own domain, with a valid certificate.** Fault, the host's own address is used, so cookies are not first party. Fix, the subdomain.
- [ ] **H4. It answers from outside.** Open the health or test address the host gives. Fault, an error. Fix, DNS or certificate.
- [ ] **H5. It holds at the busiest hour.** Fault, one small server. Fix, more than one, with room to grow and an upper limit.
- [ ] **H6. Alerts reach two people.** Errors, no traffic, cost. Fault, one inbox. Fix, test each by making it fire.
- [ ] **H7. Logs hold no more than needed.** Fault, full requests kept for months, with personal data. Fix, errors only, short life.
- [ ] **H8. The tag's script is served as intended.** Fault, assumed to come from your own address and still from the vendor's. Fix, read the network log.

## Web side
- [ ] **W1. All events go to the server address.** Filter the log by it. Fault, some still go straight. Fix, find the tag with its own settings.
- [ ] **W2. No event goes both ways to GA4.** Fault, two. Fix, one route.
- [ ] **W3. `event_id` is on each event that has a server copy.** Fault, on purchase only. Fix, all shared events.
- [ ] **W4. Browser pixels carry the same id.** Read the pixel's own request. Fault, the id is in the data layer and not in the pixel. Fix, map it.
- [ ] **W5. The page still works if the server is down.** Block its address and buy in test mode. Fault, the page waits. Fix, load without waiting.
- [ ] **W6. Security policy allows the new address.** Fault, blocked on checkout only. Fix, add it to each policy.
- [ ] **W7. Speed is measured before and after.** Fault, "faster" with no figures, though no script was removed. Fix, the same three pages, the same tool.

## Server side
- [ ] **S1. Each request is claimed by one client.** Fault, none, so nothing happens. Fix, the path or the client's settings.
- [ ] **S2. Each tag names its events.** Fault, an ad tag on all events. Fix, a list.
- [ ] **S3. The answer from the vendor is read.** Fault, the tag is green and the vendor returned an error. Fix, open the outgoing request.
- [ ] **S4. Visitor address and browser string are passed.** Fault, the server's own. Fix, map from the request.
- [ ] **S5. The page address sent is the visitor's page.** Fault, the server's address, or one full of tokens. Fix, map and clean.
- [ ] **S6. Fields are sent by list, not all.** Fault, the whole event goes to each vendor. Fix, remove what is not needed.
- [ ] **S7. Secrets sit in the server container only, and few people can open it.** Fault, a token in the web container. Fix, revoke it today, make a new one.
- [ ] **S8. Templates come from a known maker and are current.** Fault, an old community template. Fix, read its permissions, update on test first.
- [ ] **S9. Bots are refused.** Fault, the address receives events with no browser behind them. Fix, drop requests with no valid ids or from wrong hosts.

## Ids
- [ ] **I1. The id is made once.** Fault, each side makes one. Fix, browser or backend makes it, the other reads it.
- [ ] **I2. It is the same text.** Fault, `10482` and `purchase_10482`. Fix, one rule in one place.
- [ ] **I3. Event names match for each vendor.** Fault, `purchase` beside `Purchase`. Fix, map to the vendor's own spelling on both.
- [ ] **I4. A page reload keeps the order's id.** Fault, a random id each time. Fix, build it from the order.
- [ ] **I5. No two events share one id.** Fault, the visit's id is used for all. Fix, one for each event.
- [ ] **I6. Both copies arrive within the vendor's time limit.** Fault, a nightly upload long after the browser's. Fix, send sooner. Meta and TikTok both give 48 hours. Read the current limit in each vendor's help.
- [ ] **I7. Retries keep the id.** Fault, a new one at each try. Fix, store it with the job.
- [ ] **I8. A day of ids was matched with the script.** Fault, "the tool looks fine". Fix, `scripts/match_events.py`.

## Match data and consent
- [ ] **M1. The state is in each request.** Fault, only in the first. Fix, the web tag's settings.
- [ ] **M2. Each server tag acts on it.** Reject, then buy in test mode. Fault, an outgoing call to an ad platform. Fix, a condition on that tag.
- [ ] **M3. Unknown state counts as no, where the owner decided visitors are asked.** Fault, a missing state is read as yes. Fix, the condition.
- [ ] **M4. Fields are only those agreed.** Fault, date of birth sent since the platform accepts it. Fix, the agreed list.
- [ ] **M5. Cleaned, then hashed, once.** Test with a known value and compare. Fault, the hash of a capital letter version. Fix, clean first.
- [ ] **M6. Click ids and browser ids are not hashed.** Fault, all fields hashed. Fix, by the vendor's list.
- [ ] **M7. Empty fields are left out.** Fault, one hash seen on many rows. Fix, a check before hashing.
- [ ] **M8. The match score is read, not chased.** Fault, more personal fields added to lift a score. Fix, agreed fields, sent well.

## Backend events
- [ ] **B1. Sent on the true moment.** Payment confirmed. Fault, order created. Fix, the later status.
- [ ] **B2. Sent once.** Fault, each status change sends it. Fix, a flag on the order.
- [ ] **B3. A queue holds it if the vendor is down.** Fault, lost. Fix, retry with the same id, then an alert.
- [ ] **B4. It carries client id and session id.** Fault, a sale with no source. Fix, save both at checkout.
- [ ] **B5. The time is the sale's, with its zone.** Fault, the sending time. Fix, map the order's.
- [ ] **B6. Tests, staff and imports are left out.** Fault, an old order import sends a thousand sales. Fix, a date limit and a channel filter.
- [ ] **B7. Each answer is logged for each order, without personal data.** Fault, nobody can say what was sent. Fix, order id, vendor, time, result.

## Proof
- [ ] **P1. Two weeks each side, same weekdays.** Fault, a sale on one side. Fix, move the window.
- [ ] **P2. Shares of the backend are compared, not counts.** Fault, "conversions up 20 percent" in a growing month. Fix, the share.
- [ ] **P3. Kept events are never above the backend.** Fault, more. Fix, ids, before anything else.
- [ ] **P4. Ten server only events were looked up as real orders.** Fault, tests or bots. Fix, B6 or S9.
- [ ] **P5. GA4 sessions, countries and devices hold.** Fault, one city or one device takes over. Fix, S4.
- [ ] **P6. Cost for each recovered event is stated.** Fault, left out. Fix, monthly cost divided by recovered events.
- [ ] **P7. Better results are not claimed from better counting.** Fault, "sales rose". Fix, "more of the sales are seen".

## Running
- [ ] **U1. A named person has the monthly list.** Fault, the builder left. Fix, a name, or switch it off.
- [ ] **U2. Tokens have an owner and an end date.** Fault, tied to a person. Fix, a system user, a reminder.
- [ ] **U3. Changes are tested in a second environment.** Fault, edited live. Fix, preview, then version, then publish.
- [ ] **U4. The bill is read monthly.** Fault, a jump nobody saw. Fix, logging, bots, then size.
- [ ] **U5. The host's version is current.** Fault, a year old. Fix, update on test, then live.
- [ ] **U6. Platform notices are read.** Fault, an old API version stops. Fix, one inbox, read weekly.
- [ ] **U7. The way back was tried.** Fault, a plan never run. Fix, once, on a quiet day.
- [ ] **U8. The document says who receives what.** Fault, only the builder knows. Fix, one table, event by vendor by field.

## By route

| Route | Run first | The usual surprise |
|---|---|---|
| Store platform's app | E4, I3, M2 | It was already on, so yours is the second sender |
| Purchase from the backend | B1, B2, B4 | Sales arrive with no source |
| CRM upload | I6, M3, B5 | Rows are too old when they are sent |
| Managed host | H1, H7, S6 | The vendor holds the account and the logs |
| Own cloud | H5, H6, U4 | Logs cost more than servers |

## Taking over a container
1. Get owner access to the host, the container, the DNS and each platform. In that order.
2. Export the container. List each tag, its events, its fields, its token's owner.
3. Watch one hour of requests. Which clients claim, which fail.
4. Run E4 and the id match for a day.
5. Run reject. This is the first thing to repair if it fails.
6. Compare the last bill with the traffic.
7. Change nothing for a week unless M2 or S7 fails.

## When something looks wrong

| Seen | Look at | Then |
|---|---|---|
| Conversions jump on launch day | P3, I1, E4 | Pause the newest sender with a yes |
| Everything from one city | S4 | Map the visitor's address |
| Server events rejected | S3, U2 | Read the vendor's reason, then the token |
| Overlap falls slowly | I6, W4, U5 | Compare one order on both sides |
| No events since an hour | H4, H5, H6 | Switch to the way back, then look |
| Bill doubled | H7, S9 | Logging, bots |
| Match score fell | M1, M5, M7 | A form field or consent wording changed |

## Fix methods, smallest first
1. **Second sender.** Turn the app's server events off, or yours. Proof, one source in the platform's test tool.
2. **Trigger too wide.** Name the events. Proof, the outgoing calls for a page view are GA4 only.
3. **Id rule.** One place makes it. Release web, server and app together. Proof, the script on the next full day.
4. **Visitor address.** Pass it on. Proof, your own test shows your country.
5. **Consent condition.** On each vendor tag. Proof, a rejected test order sends nothing.
6. **Token moved.** Revoke, create under a system user, store on the server.
7. **Backend sender.** Queue, flag, log. Run beside for a week into a test tool before it counts.
8. **Needs approval.** DNS, billing, customer fields, switching live traffic, switching off.

## The way back
Write it before launch and keep it to one page.
- The web container version to publish, by number.
- Which app or tag to switch on again.
- Who may do it at night.
- What to tell the ad team, since counts will move.
- What to check in the first hour. One order, one lead, one page view.

## Questions for a vendor
- Who owns the account and the data if we leave, and how do we take it with us.
- Where are the servers, who can read requests, how long are logs kept.
- What happens above the plan's limit. Dropped, slowed or billed.
- How are ids shared between browser and server in your set up. Show one order.
- How is a refusal of consent passed on. Show one rejected order.
- Which figure do you promise, against what baseline, and who measures it.
