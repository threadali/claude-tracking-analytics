---
name: conversion-tracking
description: Set up, audit or fix conversion tracking for ad platforms, covering Google Ads, Meta, LinkedIn, TikTok and Microsoft Ads, with one primary conversion for each real outcome, values, click ids, enhanced conversions, browser and server events without double counting, offline conversions from the CRM and the checks that prove each platform is recording. Use when asked to set up or fix conversion tracking, the Meta pixel or Conversions API, Google Ads conversions or enhanced conversions, why an ad platform shows no conversions or too many, whether to import GA4 key events into Google Ads, how to send qualified leads or closed deals back to ad platforms, or to audit pixels before scaling spend.
metadata:
  version: 1.1.0
---

# Conversion tracking

Analytics tells you what happened. An ad platform's conversions tell its bidding what to chase. Feed it late, doubled or junk signals and it spends your money chasing the wrong people. This skill sets a clean signal for each platform and proves it arrives.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **Propose, do not apply.** Every change in an ad account is made by its owner or with their yes for that change.
- **Ask first**
  - Changing which action is primary. Bidding relearns and results wobble.
  - Pausing or removing an action, a pixel or an import.
  - Sending a test order or lead.
  - Sending any customer contact detail to a platform, even hashed.
  - Uploading offline conversions. Uploaded rows are hard to take back.
- **Never**
  - Inflate a value or count a soft step as a sale to feed the algorithm more signal.
  - Upload a customer list, a token or an access key into chat or a sheet that others can open.
  - Send data for a visitor who declined.
  - Quote a platform's default window or limit from memory. Read it in the account.
- **Where facts come from.** The backend for how many, the ad account's conversion settings for what is counted, the live page for when it fires, then reports. If platform and backend disagree, the backend is the count and the platform is a claim.

## 0. Start
1. The platforms in use and the monthly spend on each.
2. The real outcomes. An order, a booked call, a qualified lead, a closed deal.
3. What exists today. Tags, pixels, imports, and what each platform reports against the backend.
4. Where the consent banner applies and whether the site collects an email or phone at conversion.

**The sale decides the setup.**

| Business | Primary action | What changes |
|---|---|---|
| Online store | Purchase with real value | Order id for repeat protection, catalogue ids, refunds decision |
| Lead generation, quick sale | Lead accepted by the server | One for each click, fixed value for each form type |
| Lead generation, long sale | Lead now, qualified lead later | Click ids in the CRM, offline upload, a switch date |
| Calls | Answered call over an agreed length | Call tracking, or the platform's call reporting |
| Subscription software | Trial or account now, first payment later | The payment happens on the server, so send it from there |
| Appointments on a third party page | Confirmed booking | The tool's own event or a webhook, see `tracking-debugging` for broken domains |

**The job decides the depth.** New setup runs steps 1 to 8. "It shows no conversions" starts at step 1, then the under counting ladder. "It shows too many" starts at step 1, then the over counting ladder. An audit before scaling spend runs all, works through the 70 lines in `references/checks.md` for each platform, and ends with the judgement.

## 1. Inventory every action
One row for each conversion action on every platform, including old and paused ones. Save it as a CSV with the columns the script asks for and run it from the skill's folder.

```
$ python scripts/audit_conversions.py assets/sample-actions.csv --backend order=480 lead=60
Level  Where                                Finding
ERROR  Google Ads                           2 primary actions for one order, Purchase tag and GA4 purchase. Reported results are inflated.
ERROR  Google Ads, Call button              Bidding chases a click, not a result.
ERROR  Microsoft Ads                        No primary action. Bidding has nothing to aim at.
WARN   Google Ads, Call button              Leads counted every time. A double send is two leads.
WARN   Meta, Purchase                       Fires on a page that can reload. Needs a one time push.

Platform       Outcome     Claimed  Backend  Ratio  Reading
Google Ads     lead             96       60   160%  Impossible, over counting
Google Ads     order           546      480   114%  Impossible, over counting
Meta           order           214      480    45%  Possible

Actions 5, errors 3, warnings 2
```

How to read this run. Google Ads claims more orders than the store took, because its tag and its GA4 import are both primary. Its lead goal is a tap on a phone number, which beats the real lead count as well. Meta's number is possible, which does not make it right. Microsoft Ads has nothing to aim at.

Use `python3` where `python` is not found. Then look by hand for what a list hides.
- Campaigns with their own goal that ignore the account setting.
- Conversions fed by another account under a manager account.
- Actions created by an app or a template that nobody chose.
- Automatic events a pixel detects by itself.

## 2. Choose the primary
| Situation | Setting |
|---|---|
| The outcome the business is paid for | Primary |
| The same outcome arriving a second way, such as a GA4 import beside the platform tag | Observe only, or remove |
| A soft step such as a page view or a scroll | Observe only |
| Leads where quality varies | Primary on the qualified lead sent back from the CRM once volume allows |

Checks before naming a primary.
- [ ] It is something the business would pay for.
- [ ] It happens often enough for bidding to learn. Read the platform's current guidance. If it is rare, step one stage earlier, not to a click.
- [ ] It arrives within a few days of the click.
- [ ] Its count can be compared with the backend.
- [ ] Exactly one on each platform for each outcome.

## Count settings
- **Orders.** Count every one.
- **Leads.** Count one for each click, so a person who sends the form twice is one lead.
- **Value.** Real order value for stores. For leads, an agreed value for each lead type, revised when close rates are known.

**A lead value you can defend.** Average sale value times the share of leads that close, by lead type. An illustrative sum. A 2,000 sale and 10 closes in 100 leads gives 200. Write the period it came from and redo it each quarter. With no close data, use relative values, such as demo 3 and brochure 1, and say they are relative.

## 3. Fire on success
- The trigger is the server's yes, see the trigger ladder in `gtm-setup`.
- GA4 and every platform hang on the same trigger, so their counts can be compared.
- The event carries value, currency and the order or lead id.
- A declined card, a missing field and a reload fire nothing.

## Platform sheet
| Platform | Browser tag | Server route | Click id to keep | Repeat protection | Where to verify |
|---|---|---|---|---|---|
| Google Ads | Google tag with a conversion event, or an imported GA4 key event | Enhanced conversions, offline import | `gclid`, `gbraid`, `wbraid` | Order id as transaction id | Conversion status and Tag Assistant |
| Meta | Pixel | Conversions API | `fbclid`, kept in the `_fbc` cookie | Same event name and `event_id` from both sides. Two browser copies are not merged | Events Manager test events |
| LinkedIn | Insight Tag | Conversions API | `li_fat_id` | Event id from both sides, one rule for each side | Campaign Manager conversion status |
| TikTok | Pixel | Events API | `ttclid` | Same event name and `event_id` from both sides | Events Manager test events |
| Microsoft Ads | UET tag | Offline conversion import | `msclkid` | The goal's count setting, unique or all | UET Tag Helper and goal status |

Build steps, checks and usual faults for each platform, and the offline route, are in `references/platforms.md`. The checks that hold for every platform, with fault and fix, are in `references/checks.md`.

## 4. Keep the click id
- Capture on landing, not on the form page. The id is gone after the first internal click.
- Store it with the time and page, for no longer than the platform can use it.
- Hidden fields on every form, chat and booking tool.
- A field in the CRM for each platform's id. One shared field gets overwritten.
- Test with a made up value in the address, such as `?gclid=test123`, and find it on the CRM record.

## 5. Add match data
- Only with consent, only fields the customer gave at the moment of conversion.
- Lowercase and trim the email. Put phones in international form. Then hash with SHA-256.
- Never hash an empty value. The hash of nothing looks like a real customer and matches thousands of rows.
- Check whether the platform or tag hashes for you. Hashing twice matches nobody.

## 6. Send the server copy
Worth it only when browser tracking is clean and spend justifies it. One event id, made once, sent both ways. `server-side-tracking` decides and plans it.

## 7. Consent
Every tag has its requirement and passes accept and reject. Server copies obey the same choice. `consent-mode` holds the tests.

## 8. Verify
For each platform and each primary action.
- [ ] Success case. The event shows in the platform's test tool with its value, currency and id.
- [ ] Failure case. Nothing shows.
- [ ] Reload. The count does not grow.
- [ ] Browser and server copies merge into one.
- [ ] Reject. Nothing leaves for that platform.
- [ ] Seven full days later, platform count against backend, with the window written beside it.

The ten tests in order, with how to clean up after a test order, are in `references/checks.md`.

## Audit verdicts
| What you see | Verdict |
|---|---|
| Platform conversions above the backend count | Over counting. Look for two primary actions on one outcome, a tag on a page that reloads, or a missing repeat key |
| Platform conversions far below the backend | Under counting. Look for consent blocking, a tag that fires on click and not on success, or a broken thank you page |
| Conversions with no value | Value or currency is not passed. Value based bidding cannot work |
| Browser and server events both counted | The event id differs between the two or is missing |
| A jump on the day a tag changed | Treat the new number as a new baseline, not as growth |

**Over counting ladder.** Stop at the first yes.
1. Two primaries on one outcome.
2. Two tags or an app and a tag for one platform.
3. The confirmation page repeats. On Meta an id does not stop this, since it merges only a browser copy with a server copy.
4. Browser and server ids differ.
5. The event fires on click or page load.
6. Views are included in the number being compared.

**Under counting ladder.**
1. The action is not included in the campaign's goals.
2. The tag never fired on the live site. Published version, right page, right template.
3. The click id is lost in a redirect.
4. Consent blocks it, and the update never arrives after accept.
5. The buyer pays elsewhere and does not come back.
6. The conversion is recent. Platforms date it to the click, so the last days always look low.

## Places a careless pass misses
- The phone number in the header that dials without a trace.
- Thank you messages that appear on the same page, with no new address.
- A form tool's native connection to an ad platform, sending the same lead again.
- A test form or staging site that feeds the live pixel.
- An agency's old pixel still on the site and still learning from your buyers.
- Refunded orders that stay counted.
- Existing customers who sign in through the lead form.
- Spam. A flood of cheap leads can be the bidding doing exactly what it was told.

## Judge each platform
Bidding can trust the signal when the script shows no error, the first four lines hold and consent is respected. A gap in the rest is named and goes into the actions.

| Part | Holds when |
|---|---|
| Right goal | One primary for each outcome, and it is a result |
| Fires on success | Failure, reload and triple click all tested |
| Value and id | Real value, currency, unique id |
| No double counting | Import, app, browser and server copies settled |
| Click id and match data | Reaches the backend, consent respected |
| Agrees with the backend | Ratio is possible, steady and explained |
| Written down | Window, count setting and change dates logged |

## Fix order
- **Quick.** Demote the duplicate primary, correct count settings, remove click goals from bidding, write down windows.
- **Small.** Pass value and id, attach conversions to campaigns, add minimum call length.
- **Medium.** Success triggers, hidden click id fields, consent requirements.
- **Large.** Server events, CRM uploads, value by lead type.
- **Needs approval.** Any change of primary, any customer data sent out, any upload.

The method for each fix, and a swap day plan for a new primary, are at the end of `references/checks.md`.

Change the primary in a quiet week. Note the date in every report that crosses it. Compare after a full buying cycle, not the next morning.

## Illustration, a booking business
A made up holiday home marketplace earns a fee when a stay is booked. Every figure is illustrative.
- **Primary.** A confirmed booking with its fee value, not a search or a saved home.
- **Late signal.** Stays are often planned weeks ahead, so a seven day window would hide bookings that a longer one shows. The window goes beside the number.
- **Cancelled bookings.** 100 bookings with 12 cancelled is 88 for the business and 100 for the platform. Decide which one bidding should chase.
- **Two sides.** A new host is a different outcome with a different value, so it needs its own action and never shares a primary with guests.

## Confirm with the owner, only when it changes the work
- **Which outcome is worth bidding on.** Recommend the paid one, or the qualified lead.
- **What a lead is worth.** Recommend the sum above, or relative values.
- **May contact details be hashed and sent.** Recommend asking whoever owns privacy.
- **Is the unknown pixel yours.** Recommend pausing it.

## Rules that matter
- Never optimise toward a click on a button. It rewards the platform for cheap clicks.
- One source for each outcome. A GA4 import and a platform tag on the same order, both primary, doubles reported sales.
- Hash personal data before it leaves the browser or server, and send it only with consent.
- A platform's own count is its claim. Judge channels against the backend with `attribution-analysis`.
- Changing the primary action resets the platform's learning. Plan the change and avoid peak weeks.
- Write the date of every change in a log. A conversion jump without a log entry is a tracking change until proven otherwise.

## Output format
The inventory, target setup and action list are tables. Findings are short bullets with the account, the action's exact name and the proof.
1. **Answer.** Can bidding trust its signal today, for each platform.
2. **Inventory** and the script output.
3. **Findings**, worst first. Check id, what was seen, where, effect on spend, fix. Then one line for each group that passed.
4. **Target setup.** Platform, outcome, primary, source, count, value, id, window.
5. **Actions.** Number, action, who, effort, expected effect, date it goes live.
6. **Verification** for each platform, or not checked.
7. **Platform against backend**, seven days.
8. **Still open.**

When a source is missing, print it. `skipped: LinkedIn, no account access. Setup taken from the description.`

## Done means
One primary for each outcome on each platform, every check id has a result for each platform, every verify line ticked or marked not checked, the script shows no error, the change log has a date, and a review is booked after one buying cycle.

## Related skills
- Build it. `gtm-setup`, with the target setup table.
- Store payloads. `ecommerce-tracking`.
- Consent and server route. `consent-mode`, `server-side-tracking`.
- Counts still differ. `data-reconciliation`, with ids from both sides.
- Signal is clean. `attribution-analysis` decides what to believe and where money goes.

## Limits
Say which accounts were seen and which were described. Platform menus, tool names and default windows are those of December 2026 and change often. This skill proposes settings. A person applies them in each ad account.
