---
name: server-side-tracking
description: Decide whether server side tracking is worth it and plan it, covering a server side Google Tag Manager container on your own subdomain, the Meta Conversions API and other server events, event id deduplication with the browser tag, consent forwarding, cost and the before and after test that proves it helped. Use when asked about server side tracking, server side tagging, server side GTM or sGTM, the Conversions API or CAPI, first party tracking, losing conversions to ad blockers or Safari cookie limits, how to deduplicate pixel and server events, or whether a small site needs server side tracking at all.
metadata:
  version: 1.1.0
---

# Server side tracking

Server side tracking moves part of the measurement from the visitor's browser to a server you control. It recovers some lost signal and gives you control over what each vendor receives. It also costs money and attention every month, so the first job is to decide whether it pays.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **Verdict before design.** Say "not yet" plainly when the browser setup is untidy or the sums do not add up.
- **Ask first**
  - Anything that costs money each month. Give the current quote, not a figure from memory.
  - DNS records, cloud projects and billing.
  - Sending any customer field to a vendor.
  - Switching live traffic to the server.
- **Never**
  - Use it to track a visitor who declined, or to rename a vendor's request so that a blocker misses it for that purpose.
  - Put tokens in the web container, a chat or a shared sheet.
  - Turn on every platform at once.
  - Promise a share of recovered conversions. Measure it.
- **Where facts come from.** The backend for real outcomes, the host's current price page and invoice for cost, each platform's current help for ids and fields, both previews for what is sent. If a vendor's sales page and your own baseline disagree on the gain, use your baseline.

## 0. Start
1. Monthly ad spend by platform and how much of the budget is steered by platform conversions.
2. The gap today between platform or GA4 conversions and the backend.
3. Whether the browser setup is already clean. One container, events on success, consent wired.
4. Who will host and maintain a server container, and the budget for it.

## Is it worth it
| Situation | Answer |
|---|---|
| Browser tracking is still messy | Not yet. Fix the browser setup first. A server copies its mistakes |
| Small spend, short buying cycle, gap under control | No. The monthly cost and upkeep outweigh the gain |
| Meaningful spend on Meta or Google, bidding on conversions, a visible gap | Yes |
| Long buying cycle where the sale happens offline days later | Yes, mainly to send CRM outcomes back |
| The aim is to track people who declined consent | No. That is not what it is for and it puts the business at legal risk |

**Do the sum before saying yes.** All figures from the owner.
1. Real outcomes in a month, and what the platform received. The difference is the gap.
2. Take off visitors who declined. That part never comes back.
3. The rest is the most it could recover. Assume a part of it.
4. Value. Better bidding on the spend at stake, or recovered reporting only. If nobody bids on the signal, it is reporting only.
5. Cost. Hosting, set up hours, and an hour or two each month from a named person.
6. Yes when value beats cost in a careful case, not in the best one.

An illustrative sum. 480 orders, 350 received, gap 130. About 90 of them declined. 40 can be recovered, 8 percent of orders. On small spend that rarely pays for hosting and care. On large spend with bidding it can.

**If yes, pick the smallest thing that solves it.**

| Problem | Smallest answer |
|---|---|
| Buyers lost on a payment redirect | One purchase event from the backend |
| One ad platform misses sales on a store platform | That platform's official app with server events |
| Offline sales missing | CRM upload, no container |
| Several platforms, own checkout, consented match data | Server container |
| Vendor scripts slow the page | Remove scripts first, then a server container |

## What it fixes and what it does not
| It helps with | It does not fix |
|---|---|
| Requests to vendor domains blocked in the browser | A visitor who declined consent |
| Short lived browser cookies, by setting them from your own server | Attribution disagreements between platforms |
| Page weight, by moving vendor scripts off the page | Events that were wrong before they left the browser |
| Control over which fields each vendor receives | App tracking limits on phones |
| Sending offline outcomes from the CRM | The need to test and maintain it |

## The method
1. **Pass the entry check.** Browser container is ready to hand over by the judgement in `gtm-setup`, consent passes its tests, one primary for each outcome.
2. **Record two weeks of baseline.** Platform count, GA4 count, backend, accept share, page speed.
3. **Choose host and subdomain.** The build guide has the questions to ask.
4. **Create the server container**, GA4 only.
5. **Point the web tag at it.** Stop the direct route.
6. **Hold a week** and compare sessions and events.
7. **Settle the ids**, one rule for each event.
8. **Add one ad platform**, with its field list and consent rule.
9. **Test in both previews**, accept and reject.
10. **Match a day of ids** with the script.
11. **Add the rest, one each week.**
12. **Compare two weeks after** with the baseline, then decide to keep, fix or switch off.

Hosting, containers, match fields, preview test, launch order and monthly care are in `references/build.md`.

To decide, sign off or judge one that somebody else built, work through `references/checks.md`. It holds 75 checks with fault and fix, what to run first by route, how to take over a container, the way back and questions for a vendor.

## Deduplication
| Platform | The rule |
|---|---|
| Meta | A browser and a server event with the same event name and the same `event_id` count once, within 48 hours. Two copies from the same side are not merged |
| TikTok | The same event name and `event_id` on the pixel and the Events API count once, within 48 hours |
| LinkedIn | The same event id on the Insight Tag and the Conversions API counts once, under the tag's rule. Each side needs its own conversion rule |
| Google Ads | The same order id counts once inside one conversion action |

Read on each platform's own pages on 26 December 2026. Create the id once in the browser, for example the order number plus the event name, and pass that same value both ways. Two ids made separately never match.

**Prove it with a day of events.** Export event name and id from both sides and run this from the skill's folder.

```
$ python scripts/match_events.py --browser assets/sample-browser.csv --server assets/sample-server.csv --backend 50
Event                Both  Browser only  Server only  No id   Kept  Overlap
Lead                    0            12           13      0     25       0%
Purchase               35             5            8      1     49      73%

Note  Lead. No id is shared. The two sides make their own ids and every event counts twice.
Note  Purchase. 1 copies have no id, so none of them can be merged.
Note  Purchase. 1 extra copies from the same side. Look for a second tag or a retry.

Purchase kept 49 against 50 in the backend, 98%. Not above the backend.
```

How to read this run. Purchases share ids and the server adds eight the browser missed, which is the gain. One server purchase has no id and one is sent twice. Leads share nothing, because each side makes its own id, so every lead counts twice. Fix leads before looking at results. Use `python3` where `python` is not found.

- Overlap ideally 70 percent or more for money events. Less means one side is failing or the ids differ.
- Kept above the backend is always a fault.
- Server only events are the recovered ones. Check that a few are real orders.

## The proof it helped
| Measure | Before | After | Reading |
|---|---|---|---|
| Platform conversions as a share of backend orders | Fill | Fill | Should rise toward, not above, the backend |
| Share of events received from both sides | Not applicable | Fill | Most events should arrive both ways |
| Events counted twice | Fill | Fill | Should be none. A rise means the ids do not match |
| Monthly hosting cost | 0 | Fill | Compare with the value of the recovered conversions |

**Read the result honestly.**

| After against before | Say |
|---|---|
| Share of backend up by a few points, no repeats | It works. State points and cost for each recovered conversion |
| Above the backend | Double counting. Not a success |
| No change | Little was being lost, or the server copies the browser's gaps |
| Up in the week a campaign began | Cannot be separated. Compare shares, not totals |
| GA4 sessions jump | Two routes to the property |

## Places a careless build misses
- Every visit located in the data centre's city.
- The visitor's browser string replaced by the server's, so all devices look the same.
- An ad platform tag firing on every event.
- Test event codes left in the live tag.
- An access token tied to a person who leaves.
- Consent sent in the first request and missing in later ones.
- The store app sending its own server events beside yours.
- Bots that now reach the server directly.
- Refunds, still sent by nobody.
- The preview address left open.

## Judge the build
Double counting or a tag firing after reject is a stop, whatever else holds. Keep the build only when the reason and the proof hold as well. A gap in fields or running is fixed before the next platform is added.

| Part | Holds when |
|---|---|
| Reason | Sum written, smallest answer chosen |
| Ids | Every money event merges, none without an id |
| Consent | Reject silent on both sides, backend events carry the choice |
| Fields | A list for each vendor, hashing right, tokens safe |
| Running | Alerts, owner, monthly check, way back |
| Proof | Two weeks each side, shares against the backend |

## Fix order
- **Quick.** Test codes out, trigger narrowed, billing alert, logging down.
- **Small.** One id rule, visitor address passed, app or tag switched off.
- **Medium.** Consent on every request, field lists, backend purchase.
- **Large.** Move host, add platforms.
- **Needs approval.** All DNS, billing and customer data.

## Illustration, a business that sells after the visit
A made up car maker lets people book a test drive online, and the sale, if there is one, comes later.
- The browser sees a booking. The value arrives weeks later in another system.
- The useful server event is not a second copy of the booking. It is "order placed", sent from the CRM with the booking's id.
- So the smallest answer is an offline upload. A server container adds nothing to that gap.

## Confirm with the owner, only when it changes the work
- **Who looks after it each month.** With no name, recommend not building it.
- **Which customer fields may be sent.** Recommend none until the privacy owner answers.
- **Your cloud or a managed host.** Recommend managed when there is no engineer.

## Rules that matter
- More conversions than the backend after launch means double counting, not success.
- Send each vendor only the fields it needs. The server makes that possible, so use it.
- Hash emails and phones before they leave your server and send them only with consent.
- Keep the browser pixel unless the platform advises otherwise. The two together with one id is the usual setup.
- Set a cost alert on the host. Request logging left on can cost more than the servers.
- Name an owner. A server container nobody watches fails silently.

## Output format
Event list, comparison and actions are tables. The rest is short bullets.
1. **Verdict.** Now, later or no, with the sum.
2. **Smallest answer** and why the larger ones were left out.
3. **Design in five lines.** Sender, receiver, subdomain, vendors, owner.
4. **Event list.** Event, id rule, browser, server, fields for each vendor, consent.
5. **Build steps** with who does each and the hold weeks.
6. **Test results** from both previews and the id match.
7. **Before and after.**
8. **Cost** from a dated quote, and monthly care.
9. **What does not hold, way back, still open.**

When a source is missing, print it. `skipped: hosting quote, not supplied. Verdict covers the gain only.`

## Done means
No event is kept twice, reject is silent on both sides, two weeks are compared as shares of the backend, a named person has the monthly list, and the way back was tried once.

## Related skills
- Entry check. `gtm-setup`, `consent-mode`, `conversion-tracking`.
- Baseline and result. `data-reconciliation`.
- Store purchase. `ecommerce-tracking`.
- What to do with better signal. `attribution-analysis`.

## Limits
Hosting prices and platform rules change, so get the current price from the host and the current deduplication rule from each platform's help pages. Say whether the baseline numbers were supplied or are still needed. This is a plan. It does not deploy a server.
