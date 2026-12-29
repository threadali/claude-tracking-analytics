---
name: consent-mode
description: Wire a cookie banner to Google Consent Mode v2 correctly, covering the four consent signals, default and update commands, basic against advanced mode, regional defaults, tags that need their own consent checks, and the tests that prove nothing fires before a choice. Use when asked about Consent Mode v2, cookie consent and GA4 or Google Ads, a cookie banner that breaks tracking, why GA4 traffic dropped after adding a banner, ad_user_data or ad_personalization warnings in Google Ads, how to check that tags respect consent, or how to set up a consent platform with Google Tag Manager.
metadata:
  version: 1.1.0
---

# Consent mode

A cookie banner that is not wired to the tags does one of two things. It tracks people who said no, or it silently drops people who said yes. This skill wires the banner to Google's consent signals and proves the result in the browser.

This is a technical method, not legal advice. Which visitors must be asked, and for what, is a legal question for the business. Point them to the regulator's and the platform's own pages, listed at the top of `references/checks.md`.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **Technical method, no legal answers.** When asked "do we have to", say it is a question for the business or its counsel, and carry on with the wiring for either answer.
- **Ask first**
  - Setting or changing any default, region rule or category mapping.
  - Choosing advanced mode.
  - Publishing the container or switching the banner on.
  - Adding, removing or recategorising a vendor.
- **Never**
  - Default to granted where the owner has said consent is needed.
  - Suggest wording, colours or steps that push people to accept.
  - Recover a declined visitor by server tagging, fingerprinting or a renamed cookie.
  - State a country's rule, a fine or a deadline from memory.
  - Say the site is compliant. Say which tests passed.
- **Where facts come from.** What the browser does, then the container and banner settings, then the vendor's current help pages. The owner's written decision sets the regions and categories. If the banner's list and the network log differ, the network log is right and the list needs correcting.

## 0. Start
1. Where the visitors are and where the business has decided consent is required.
2. The banner or consent platform in use and whether it has a Google Tag Manager template.
3. Every tag on the site, Google and others, and what each one stores or sends.
4. What Google Ads and GA4 show today. Warnings, a drop in data, missing audiences.

**What is asked decides the start.**

| Asked | Start at |
|---|---|
| New banner | Step 1, whole method |
| Traffic fell after the banner | Tests 2, 6 and 9, then compare the gap with the decline share |
| A warning in Google Ads | Whether all four signals are sent, then whether the update reaches the tag |
| Does the site respect consent | Script, then the full test sheet. Change nothing |
| Moving to another banner tool | Record today's test results first, so the change can be compared |

**The banner decides the wiring.**

| Banner | Wiring |
|---|---|
| Tool with a tag manager template | Template on Consent Initialization. The template sends default and update |
| Tool with its own script only | Default in the page above the container, update from the tool's callback |
| Home made | Default in code, update on click, saved choice read before the container on every page |
| The store platform's own | Its settings, plus proof that container tags obey it |

## The four signals
| Signal | Controls |
|---|---|
| `analytics_storage` | Analytics cookies and identifiers |
| `ad_storage` | Advertising cookies and identifiers |
| `ad_user_data` | Sending user data to Google for advertising |
| `ad_personalization` | Using the data for personalised ads and remarketing |

Map the banner's choices to the signals like this.

| Banner choice | Signals granted |
|---|---|
| Necessary only | None of the four |
| Analytics | `analytics_storage` |
| Marketing | `ad_storage`, `ad_user_data`, `ad_personalization` |

## The method
1. **List every tag**, in the container and outside it. Name, host, cookies, purpose, category.
2. **Get the owner's decision in writing.** Regions, categories, what closing the banner means, basic or advanced.
3. **Read the source** with the script.
4. **Set the default before anything else runs.** All four signals.
5. **Send the update** on the choice, on the same page, and from the saved choice on each later page.
6. **Set each tag's requirement.** Google tags have built in checks. All others need an added one.
7. **Give tags a trigger for late consent.** A tag that fires only on page load misses people who accept a few seconds later. Fire on the banner's consent event as well, once.
8. **Move or gate tags outside the container.**
9. **Set regional defaults**, the narrow region rule beside the general one.
10. **Run the twelve tests.**
11. **Publish, date it, annotate** GA4 and the ad accounts.
12. **Watch four weeks.** Gap against decline share.

## The default and the update
The default runs first, above the tag manager snippet or on the Consent Initialization trigger.

```html
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('consent', 'default', {
    ad_storage: 'denied',
    ad_user_data: 'denied',
    ad_personalization: 'denied',
    analytics_storage: 'denied',
    wait_for_update: 500
  });
</script>
```

The banner sends the update when the visitor chooses. This one is a visitor who accepted analytics only.

```js
gtag('consent', 'update', { analytics_storage: 'granted' });
```

A consent platform's own template does both for you. Use it and still run the tests. Google asks templates inside Tag Manager to set consent through the template functions and not through `gtag` commands, because those wait in a queue and can arrive after a tag has fired.

**Regions.** Add `region` to a default to limit it, with ISO 3166-2 codes such as `ES` or `US-CA`. A default with no region covers everyone else, and the narrower region wins. Google suggests limiting denied defaults to the regions where a banner is shown, so visitors with no banner are not lost. The owner decides.

**Tick for the code**
- [ ] The default stands above the container and every Google tag.
- [ ] All four signals are named in every default.
- [ ] The update names every signal the choice covers, and a withdrawal sends denied.
- [ ] The saved choice is read on each page before the container.
- [ ] If the banner fails to load, everything stays denied.
- [ ] A cached page does not carry another visitor's state.

## The source checker
Save the page source from a fresh profile and run this from the skill's folder.

```
$ python scripts/check_consent.py assets/sample-page.html
Order in the source
  Google tag config
  consent default
  Meta pixel

ERROR  Default leaves out ad_user_data, ad_personalization.
NOTE   Default has no wait_for_update. A slow banner can miss the first page view.
ERROR  Google tag config comes before the consent default.
ERROR  Meta pixel sits in the page with no consent marker. It runs before any choice.

Errors 3, others 1
```

How to read this run. The tag is configured before the default is set, two of the four signals are missing, and the Meta pixel is pasted in the page where the banner cannot reach it. All three can look fine to someone clicking the banner. Use `python3` where `python` is not found. A banner tool that sets its state by script after loading must be judged in the browser.

## Basic or advanced
| | Basic | Advanced |
|---|---|---|
| Before a choice | Google tags do not load | Google tags load and send cookieless signals with no identifiers |
| After a no | Nothing is sent | Cookieless signals only |
| Modelling in Google Ads | A general model, once its volume thresholds are met | A model built on your own account's data, once its volume thresholds are met |
| Modelling in GA4 | None | Possible, once its volume thresholds are met |
| Who picks it | The cautious choice | The fuller data choice. Confirm it with whoever owns privacy decisions |

Questions that settle it for the owner. May any request leave before a choice. Is modelled data wanted in ad reports. Is there enough volume for modelling to start. As read on 26 December 2026, GA4 asks for at least 1,000 events a day with analytics storage denied for 7 days, and 1,000 daily users who sent events with it granted for 7 of the last 28 days. Google Ads asks for 700 ad clicks over 7 days for each country and domain group. A no or an unsure on the first means basic.

## The five tests
1. **Fresh visit, no choice.** In the tag manager preview, the consent tab shows the default as denied before the first tag. No analytics or ad cookie is set.
2. **Accept all.** The update arrives on the same page. Tags fire without a reload. The `gcs` value in the GA4 request reads `G111`.
3. **Reject all.** No marketing tag fires. In basic mode no Google request leaves. In advanced mode `gcs` reads `G100`.
4. **Analytics only.** `gcs` reads `G101`. No ad platform tag fires.
5. **Next page and next visit.** The saved choice is applied before any tag, and the banner does not ask again.

These are the short run. The full sheet of twelve, with withdrawal, closing the banner, a slow banner and landing with campaign tags, and what to look at when each fails, is in `references/tests.md`. Use the full sheet before launch.

The tests show that something is wrong. `references/checks.md` finds why, with checks on decisions, inventory, default, update, tags, banner, server copies and upkeep, what to run first by type of site, and where the owner should read the rules.

## What usually breaks
| Sign | Cause |
|---|---|
| Tags fire before the banner shows | The default is set too late, or not at all |
| Accepting needs a reload before tags fire | The banner saves the choice but sends no update |
| Google Ads warns about consent signals | `ad_user_data` and `ad_personalization` are not sent |
| The Meta or LinkedIn tag ignores the banner | The tag has no consent requirement of its own |
| GA4 traffic fell on the day of launch | Expected. Visitors who decline are no longer counted |
| Traffic fell far more than the decline rate | The update is not reaching the tags of people who accepted |
| The banner returns on every page | The choice is not being saved |

## Decide each tag's category
| Tag | Usual home | Watch for |
|---|---|---|
| Analytics | Analytics | Advertising features switched on inside it |
| Ad pixels, remarketing | Marketing | Copies in store apps |
| Heatmaps and recordings | Analytics or its own | Form fields must be masked |
| A/B testing | Owner's decision | Page flicker while it waits |
| Embedded video, maps | Often marketing | Cookies set on load, use a click to load version |
| Chat | Necessary only once opened, by owner's decision | Loads its own trackers |
| Fraud and payment | Necessary | Keep it to checkout |

"Usual home" is common practice, not a ruling. The owner confirms each.

## Places a careless check misses
- The page builder's landing pages, with no banner at all.
- A second language with its own banner settings.
- The checkout or booking domain, which asks again or not at all.
- Fonts, video and maps that call other hosts before a choice.
- A tag fired on scroll or timer instead of page load.
- The withdrawal route. Often there is no link to it.
- Tags in the mail templates and the app.
- Consent kept by the browser while the banner's list of vendors has changed.
- Preview mode that remembers an older choice.

## Judge the wiring
Every line has to hold before launch, only the annotation follows it, and a test that was not run does not hold. Any request to a vendor before a needed choice is a stop, however good the rest is.

| Part | Holds when |
|---|---|
| Before a choice | Tests 1, 8 and 12 clean on every template |
| After a choice | Tests 2 to 5 exact, no reload |
| Memory | Tests 6 and 10 |
| Withdrawal | Test 7, with a visible route to it |
| Coverage | Every tag listed, categorised and gated |
| Record | Owner's decision, date, version, annotation |

## What to tell people about the numbers
- Reported visitors fall on launch day. It is a change of counting.
- Expect the fall to be near the share who do not accept. An illustrative sum. 1,000 daily visitors with 30 percent not accepting leaves about 700 in basic mode.
- Compare with the backend, not with last month.
- Year on year is unfair until a year has passed. Use shares, or the backend.
- Accept share moves with the banner's design. When the design changes, annotate again.

## Illustration, a news site
A made up news site lives on advertising and reader support, and shows visitors a consent choice in some countries.
- Article pages carry many vendors, so step 1 is most of the work.
- Embedded posts and videos in old articles call other hosts, so tests need old pages too.
- Reader support is a sale. Its confirmation needs the same tests as a shop's.

## Confirm with the owner, only when it changes the work
- **Which regions are asked.** No recommendation from this skill. Counsel or the privacy owner.
- **Basic or advanced.** Recommend basic until the privacy owner says otherwise.
- **What does closing the banner mean.** Recommend the same as reject.
- **Unknown tags.** Recommend blocking until someone claims them.

## Rules that matter
- The default must be the first thing that happens. Order is the most common fault.
- Never default to granted for visitors who must be asked.
- A reject button that is harder to reach than accept is a design choice with legal weight. Flag it and let the owner decide.
- Compare numbers across the launch date with care. The definition of a visitor changed that day.
- Do not use server side tracking to send what the visitor declined.

## Output format
Tag list, test sheet and actions are tables. Findings are bullets with the request seen as proof.
1. **Answer.** What fires when it should not, what fails to fire when it should.
2. **Decisions on file** and who made them.
3. **Tag list.** Tag, host, category, where it lives, gated or not.
4. **Checker output** and the code or settings to use.
5. **Test sheet.** Test, seen, pass, fail or not run.
6. **Actions.** Number, action, who, effort, effect.
7. **What reports will show** and the date to annotate.
8. **What does not hold, still open, questions for counsel.**

When a source is missing, print it. `skipped: container access, not given. Requirements judged from network behaviour.`

## Done means
Twelve tests are recorded, none shows an early request, the owner's decisions are written, the launch is annotated, and the gap has been compared with the decline share after a week and after four.

## Related skills
- Tag requirements and triggers. `gtm-setup`, with the tag list.
- A tag that still misfires. `tracking-debugging`.
- Ad platform copies. `conversion-tracking`, `server-side-tracking`.
- The gap after launch. `data-reconciliation`.
- Someone panics about the fall. `traffic-drop-analysis`.

## Limits
Not legal advice. Say which tests were run in a browser and which were not. Signal names are those on Google's consent mode pages on 26 December 2026. The `gcs` codes are not published by Google and are read as seen in requests. Google sets the thresholds for modelling and small sites often do not reach them.
