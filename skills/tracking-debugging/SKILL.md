---
name: tracking-debugging
description: Find and fix a specific tracking fault by following one event through the site, the tag manager container, the network request and the GA4 property until the first broken link shows, with a symptom table for missing events, double counting, (not set) values, self referrals and events that work in preview but not in reports. Use when asked why an event is not firing, why GA4 is not tracking, why conversions or page views are doubled, why a parameter shows (not set), why a tag works in preview but not live, why data stopped overnight, how to use GTM preview or GA4 DebugView, or to debug any single tracking problem.
metadata:
  version: 1.1.0
---

# Tracking debugging

A tracking fault sits in one of four places. The site, the container, the request or the property. Guessing across all four wastes hours. This skill follows one event along the chain and stops at the first link that is wrong.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **Reproduce before explaining.** A cause named without seeing the fault is a guess and is labelled as one.
- **Change one thing, then retest.** Two changes at once hide which one worked.
- **Ask first**
  - Sending a real form, a real order or anything that reaches a sales team.
  - Publishing a container version. Preview needs no approval, publishing does.
  - Turning off a tag an ad account bids on.
- **Never**
  - Enter a password or card details.
  - Paste a network log into a ticket or chat. It can hold cookies, emails and tokens. Quote the few fields needed.
  - Delete a tag, trigger or variable during a hunt. Pause it.
  - Halve or patch old numbers silently. Say which dates are wrong and by how much.
- **Where facts come from, in this order.** The network request, the `dataLayer` in the console, tag manager preview, DebugView, reports, then a description by a person. If the request and a report disagree, the request says what was sent and the report says what was kept. Both can be right.

## 0. Start
1. The symptom as expected against actual. "One lead event for each form send, GA4 shows two."
2. Since when, and what changed around that date. A deploy, a container version, a banner, a plugin update.
3. Where it happens. Every page or one, every browser or one, test visits or real ones.
4. What can be opened. The site, the container in preview, the GA4 property.

**What can be opened decides the route.**

| You have | Do this |
|---|---|
| The live site in a browser | Run the four links yourself |
| A saved network log or copied request addresses | Run the script, then reason from the hits |
| Only screenshots or a description | Match the symptom, return the tests for a person to run in order, name no cause |
| Access to GA4 but not the site | Date the fault to the hour, split by page, browser and device, then ask for one test |

**When it happens narrows the cause before any tool is opened.**

| Pattern | Look first at |
|---|---|
| Every visitor, every page, since one hour | A release, the snippet, the banner, a security header |
| One template | That template's code or a page builder outside the theme |
| One browser or device | Script errors there, or a button that exists twice in a responsive layout |
| New visitors only | Consent and the first page load order |
| Now and then | Timing. The page leaves before the hit, or the value is read before it exists |
| Only real visitors, never you | Consent, a cached page, script delay, or the internal filter |
| Only you, never real visitors | Your blocker or your test route |

## The four links
| Link | Question | Tool | Good looks like |
|---|---|---|---|
| 1. Site | Did the thing happen and did the page announce it | Browser console, `dataLayer` | One push with the right event name and values |
| 2. Container | Did the trigger match and the tag fire | Tag manager preview | The tag fired once on that event, variables filled |
| 3. Request | Did a hit leave the browser | Network tab, filter on `collect` | One request, status 204, the right event name and values |
| 4. Property | Did GA4 accept and show it | DebugView, then reports next day | The event with its parameters, not filtered out |

## The method
1. **Set up a clean bench.** New browser profile, no extensions, network log preserved across pages, cache disabled. Note the browser and the time.
2. **Do the action once.** Write the time. If the fault does not show, change one condition at a time. Phone width, reject then accept, logged in, a second visit, arriving with campaign tags.
3. **Link 1, the site.** Find the push in the console. Check the name character by character, the type of each value, and that it happens after success.
4. **Link 2, the container.** In preview click the event on the left. Read Tags Fired, then Tags Not Fired and the condition with a cross. Open the Variables tab for that event, not for the last one.
5. **Link 3, the request.** Filter on `collect`. Count requests for the event. Read the fields below. A single request can carry several events in its body, one on each line.
6. **Link 4, the property.** DebugView within a minute or so. Realtime next. Standard reports a day later.
7. **Stop at the first wrong link.** Everything after it is a consequence.
8. **Prove the cause.** Switch it off and the fault goes, switch it on and it returns. If you cannot do that, call it likely.
9. **Fix at that link**, with the smallest change.
10. **Retest** the broken event, one neighbour that shares its trigger or variable, and page views.
11. **Measure the damage.** First bad day, last bad day, size.
12. **Log it.** Date, cause, fix, container version, dates affected.

## Checks at each link
**Link 1. Site**
- One push for one action. Two means the handler is bound twice.
- The push comes after the server says yes. Test with a missing required field.
- `dataLayer` is never assigned again after the container loads.
- Numbers are numbers. `"150.00 USD"` is text.
- No email, phone or name in a push unless a tag needs it and consent allows it.
- The `ecommerce` object is cleared before each store push.

**Link 2. Container**
- The version in preview is the version you edited.
- The tag fired once, on the event you meant.
- Every variable holds a value at that event.
- No blocking trigger, schedule or firing limit applies.
- The consent the tag needs was granted at that moment.

**Link 3. Request**
- Status 204 or 200. Blocked or cancelled is a finding.
- `tid` is the live property.
- `en` spelt as planned.
- Values sit in `ep.` for text and `epn.` for numbers.
- `gcs` fits the choice made.
- `cid` and `sid` stay the same through the visit.

**Link 4. Property**
- The event shows with its parameters.
- No create or modify rule touches it.
- No data filter removes it.
- Each parameter to be reported has a registered dimension.
- It is marked as a key event if it should be.

## Reading a GA4 request
| Field | Holds |
|---|---|
| `tid` | The measurement ID. Wrong ID, wrong property |
| `en` | The event name |
| `ep.name` | A text parameter |
| `epn.name` | A number parameter |
| `dl` | The page address |
| `cid` and `sid` | The browser id and the session id |
| `gcs` | The consent state for ads and analytics. Seen as `G111` for both granted, `G100` for both denied |

A quick look at what the page has announced.

```js
console.table(window.dataLayer.filter(e => e.event).map(e => ({ event: e.event })));
```

More fields worth knowing. `dr` the referrer, `dt` the page title, `cu` the currency, `sct` the session number, `_dbg` a debug hit, `pr1` the first product.

## The hit reader
Save the network log as a HAR file, or copy request addresses into a text file, and run this from the skill's folder. It lists every GA4 event, decodes consent, and points at doubles, broken sessions, empty parameters and email shapes.

```
$ python scripts/read_hits.py assets/sample-requests.txt
#   Time  Property       Event              Consent                   Page
 1   0.0s  G-SHOP12345    page_view          ads yes, analytics yes    /quote
 2   4.2s  G-SHOP12345    generate_lead      ads yes, analytics yes    /quote
 3   5.0s  G-SHOP12345    generate_lead      ads yes, analytics yes    /quote
 4   9.1s  G-SHOP12345    page_view          ads yes, analytics yes    /slots

Note  Hit 3, generate_lead, parameter form_name is empty or 'undefined'.
Note  Hits 2 and 3 are the same generate_lead on the same page, 0.8s apart. Likely counted twice.
Note  2 browser ids for G-SHOP12345 in one visit. The session broke between pages or domains.
Note  2 session ids for G-SHOP12345 in one visit. The session broke between pages or domains.

Hits 4, notes 4
```

How to read this run. The lead was sent twice within a second, and the second copy has an `undefined` form name, so it comes from a different trigger that fires where the value does not exist. The booking domain has its own browser and session id, so cross domain linking is broken as well. Two faults, two fixes, one at a time.

Use `python3` where `python` is not found. For one request, use `--url` with the address in quotes. The three second window for doubles is a working value. Read the pairs, do not trust the count alone.

## Symptoms and usual causes
| Symptom | Usual causes, most likely first |
|---|---|
| Event never arrives | Trigger name does not match the push exactly, including capitals. Tag paused. Consent denied. Wrong measurement ID. Your own blocker |
| Event counted twice | Two installs of the Google tag. Two triggers on one tag. A page load trigger plus a history change trigger. A thank you page that reloads. An event also created inside GA4 |
| Works in preview, missing in reports | Container not published. Your visits removed by the internal traffic filter. Reports not processed yet. Real visitors decline consent |
| Parameter shows `(not set)` | No custom dimension registered. Registered after the data was sent. The variable reads the value before it exists. Wrong key or nesting in the data layer |
| Sessions restart mid journey | A domain missing from the domain list. A redirect that drops the linker value. A payment provider not on the unwanted referrals list |
| Your own site as a referrer | Pages without the tag. Cross domain not configured. UTM tags on internal links |
| Data stopped overnight | A deploy removed the snippet. A container version changed a trigger. A new banner blocks everything. A security policy blocks the request |
| Revenue is zero or odd | Value sent as text. Currency missing. Price scraped from the page with a symbol in it |
| A spike from one city with no engagement | Bot traffic. Check the hostname and the pages hit |
| Two reports disagree | Different scope, one counts users and one sessions. Rows withheld on small numbers. Sampling in a large exploration. An `(other)` row |

Step by step tests for each of these are in `references/symptoms.md`.

When no symptom fits, or before calling a fix proven, use `references/checks.md`. It holds 65 checks by what is being tracked, the method for faults that come and go, and how to word the request to a developer.

## Places a careless hunt misses
- **Two buttons, one shown.** The desktop and phone versions both exist in the page and the trigger matches only one.
- **The form plugin's own analytics add on**, sending the same lead under another name.
- **A tag in the store platform's app or customer events area**, outside the container.
- **A script manager or cache plugin** that delays tags until the first scroll. Short visits vanish.
- **An A/B testing tool** that redirects before the tag fires, turning the referrer into your own site.
- **Autofill and the Enter key.** A click trigger misses a form sent from the keyboard.
- **Embedded frames.** Forms, calendars and videos in a frame never reach the parent page's `dataLayer`.
- **The back button.** Browsers can restore a page from memory with no new load.
- **The language switcher** that lands on another domain without a decorated link.
- **A rule in GA4 itself.** Preview looks right and the report does not.

## Fixes, smallest first
| Cause | Fix | Who |
|---|---|---|
| Not published | Publish the tested version with a note | Container owner, with approval |
| Name mismatch | Correct the trigger to the site's spelling, not the reverse | Container |
| Second trigger on a tag | Remove it from the tag, keep the trigger if others use it | Container |
| Dimension missing | Register it. State that earlier rows stay empty | GA4 editor |
| Provider or own domain as source | Unwanted referrals or the domain list | GA4 editor |
| Second install | Remove the plugin or theme copy | Site |
| Script delayed by a plugin | Exclude the container from delay and combine lists | Site |
| Click based event | Replace with a push on success | Developer |
| Confirmation page repeats | Print the push once for each order, keyed in the store, not in browser storage alone | Developer |
| Security policy | Add the tag's hosts to the policy | Developer |
| Form in a frame | Message from the frame to the parent page, checked by origin | Developer |

## How sure are you
| Level | Standard |
|---|---|
| Proven | The fault was seen, and turning the cause off removed it |
| Likely | One link is wrong and the date matches a known change |
| Possible | It fits the symptom, no test done |
| Unknown | List every link and cause ruled out, and the next test |

## Judge the finish
The ticket closes when the cause is proven and the retest passed. If the fault went away and the cause was never proven, say so and keep it open. The other lines are written before closing.

| Part | Holds when |
|---|---|
| Reproduced | The fault was seen and the steps are written |
| Link | The first wrong link is named with what was seen there |
| Cause | The cause is proven by switching it off |
| Retest | The whole chain was retested after the fix, plus one neighbour |
| Damage | The affected dates and size are stated |
| Log | The change is logged with its version |

## Worked example
Symptom given. Lead count doubled from 4 December. Nothing else changed.

| Link | What was found |
|---|---|
| 1. Site | One `generate_lead` push for each form send. The site is fine |
| 2. Container | The GA4 event tag fired twice. Once on the custom event and once on a history change trigger added in the version published on 3 December |
| 3. Request | Two requests with `en=generate_lead`, a second apart |
| 4. Property | Two events for each lead from 4 December |

Cause. The form moves to a thank you route without a reload, which fires the new history change trigger, and that trigger was attached to the lead tag by mistake. Fix. Remove the history change trigger from the lead tag, publish, retest. Note for reports. Leads from 4 December to the fix date are doubled and should be halved in any comparison.

## Illustration, a journey over two domains
Many hotels hand the visitor from their own site to a separate booking engine. Picture a made up hotel group running such a hand over.
- The symptom would read "bookings show our own website as the source".
- Link 1 to 3 would all look fine on each domain alone.
- The proof sits between them. Compare `cid` and `sid` on the last page of the first domain and the first page of the second.
- Different values mean the hand over is broken, and no change to the purchase event would fix it.

## Practical notes
- Preview opens a debug session that can bypass caches. Always confirm once without it.
- A cancelled request in the network tab may still have been delivered. DebugView settles it.
- Copy the trigger name from the push. Retyping it is how the fault started.
- GA4 groups events before sending, so a request can leave a few seconds after the action. Wait before calling it missing.
- Clear the network log between tests and write the time of each action. Matching ten hits to ten clicks afterwards is guesswork.
- Leaving the page flushes waiting events. If an event shows only on leaving, that is normal.

## Output format
Short nested bullets, except the four links and the affected dates, which are tables.
1. **Symptom.** Expected against actual, since when.
2. **Answer.** Cause in one sentence and how sure.
3. **The four links.** Link, what was seen, right or wrong or not checked.
4. **Ruled out.** One line each.
5. **Fix.** What, who, effort, how to retest.
6. **Damage.** From, to, which numbers, direction, how to treat them in reports.
7. **Log entry.** Ready to paste.
8. **Still open.**

When a source is missing, print it. `skipped: container preview, no access. Link 2 judged from the requests.`

## Related skills
- The fix is a rebuild of the trigger or push. `gtm-setup`, with the four link table.
- Three or more separate faults turn up. Stop and run `ga4-audit`.
- Consent is the first wrong link. `consent-mode`.
- The purchase event is at fault. `ecommerce-tracking`, with the payload.
- The gap is between two systems. `data-reconciliation`.
- Unsure whether real traffic changed. `traffic-drop-analysis`.

## Limits
Say which links were checked directly and which rest on a description. Request field names are read from real requests. Google does not publish them as a reference, so they can change without notice. Without access to the site or the container, this skill returns the test steps for a person to run and the causes in order of likelihood.
