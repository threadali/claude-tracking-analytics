---
name: ga4-setup
description: Set up or configure a Google Analytics 4 property in the right order, covering the data stream, enhanced measurement, data retention, internal traffic filters, cross domain tracking, unwanted referrals, key events, custom dimensions, Google Signals, attribution settings and the links to Google Ads, Search Console and BigQuery, with a check that data arrives. Use when asked to set up GA4 or Google Analytics, install or configure a new property, what settings to change after creating a property, how to exclude internal traffic, set up cross domain tracking, mark a key event or conversion in GA4, register a custom dimension, or link GA4 to another Google product.
metadata:
  version: 1.1.0
---

# GA4 setup

A new GA4 property works out of the box and is wrong in about ten places. Most of those settings do not apply backwards, so the order matters and the first day matters most.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **Return the sheet, let a person apply it.** With a browser session and a clear yes, apply one group at a time and read each value back.
- **Ask first**
  - Setting a data filter to Active. It removes data for good.
  - Changing time zone or currency on a property with history.
  - Accepting terms, data sharing settings or Google Signals. These are the owner's to accept.
  - Linking an ad account or a cloud project, which may carry billing.
  - Granting or removing access.
- **Never**
  - Enter passwords or create accounts for someone.
  - Create a second property to "start clean" while the first still holds history.
  - Say data is flowing because the tag is present. Someone must have seen an event arrive.
- **Where facts come from.** The admin screens, the live site, the tracking plan, the finance or store settings for time zone and currency. If store and finance use different time zones, ask which report the numbers will sit beside.

## 0. Start
1. The sites and apps to measure and every domain a visitor crosses on the way to a sale or lead. Checkout, booking tool, payment page.
2. The tracking plan, or the three to five actions that count. With none, write a short one first with `measurement-plan`.
3. How the tag goes on the site. Google Tag Manager, a platform plugin or code.
4. The reporting time zone, the currency and where the business must ask for consent.

**The site decides what changes.**

| Site | Pay attention to |
|---|---|
| One domain, leads | Success events, once in a session, phone and chat routes |
| Store | Checkout on another domain, payment referrals, currency, every event counted, Merchant Center |
| Software with an app on a subdomain | One property, one stream, staff and customers told apart |
| Booking or donation tool on a vendor's domain | Whether the vendor allows your tag at all. Ask before promising cross domain |
| Several countries | One property with a country dimension, unless teams never compare. One currency for reporting |
| Mobile app too | Same property, separate app streams, same event names |

**New or existing property.** An existing one gets a value found column first. Never overwrite a setting before writing the old value down.

## 1. Look at what is already on the site
Save the source of four or five page types and run this from the skill's folder.

```
$ python scripts/check_install.py assets/sample-home.html assets/sample-landing.html
sample-home.html
  Ids      G-SAMPLE0001, GTM-SAMP123
  Others   none in source
sample-landing.html
  Ids      none
  Others   none in source

sample-home.html: A container and a hard coded tag for G-SAMPLE0001. Page views may double.
sample-landing.html: No Google tag in source. Confirm in the network tab before calling it missing.
All pages: The pages do not carry the same ids. Compare the lists above.

Pages 2, findings 3
```

How to read this run. The home page loads a container and a hard coded tag, so any GA4 tag inside the container counts each view again. The landing page carries nothing, so its visitors will first appear on the next page with your own site as the source. Use `python3` where `python` is not found.

Tags added by apps or by the container do not show in source. Confirm in the network tab. One `page_view` for each load.

## The method, in this order
1. **Property.** One property for one business. A site and its app share a property when the same people use both. Set the time zone and currency now, because changing them later does not restate old data.
2. **Web data stream.** Create it and open enhanced measurement. Keep page views, scrolls, outbound clicks, site search and file downloads. Turn form interactions off if the site's forms are not standard, because that event misfires often, and track forms from the plan instead.
3. **Install once.** One Google tag on every page, through Google Tag Manager where possible. Never a plugin and a container and pasted code together.
4. **Data retention.** Set event data retention to 14 months. It is often found at 2 months, which limits every exploration. Very large properties can be held at 2 months by Google.
5. **Internal traffic.** Define the office and agency addresses, then set the data filter to Testing, check it, and set it to Active. An active filter removes data for good.
6. **Domains.** List every domain the visitor crosses under the tag's domain settings. Add payment and login providers to the unwanted referrals list so a sale is not credited to the payment page. The list holds up to 50 conditions for each stream.
7. **Events and key events.** Build the events from the plan. Mark the key events. For leads, count once in a session so a double submit is one lead. Google recommends once per event and labels once per session as legacy, so this is a choice for leads only. For orders, count every event.
8. **Custom dimensions.** Register each custom parameter from the plan. Until it is registered it cannot be used in reports.
9. **Signals and identity.** Decide on Google Signals. It adds demographics and interests, and reports with demographics can withhold rows on small numbers. Signals no longer takes part in the reporting identity. Choose the identity apart from it. Device based is the plainest, blended adds user id and modelled users.
10. **Attribution settings.** Leave the reporting model on data driven unless there is a reason. Note the lookback windows, 30 days for first visits and 90 days for other key events by default, and set them to match the real buying cycle. A new window applies from the day it is set. A new model also changes the past.
11. **Links.** Google Ads, Search Console and Merchant Center where used. Link BigQuery on day one, because the export starts on the day of the link and never backfills.
12. **Consent.** Wire the banner before launch with `consent-mode`.
13. **Access.** The business owns the account from a company login. At least two administrators. Agencies get a role, not ownership.
14. **Check that data arrives.** Use the steps below, then add an annotation with the launch date.

Every setting with its value, check and cost of being late is in `references/settings.md`. Fill it as you go. How to prove each part, with the fault and the fix, is in `references/checks.md`, 52 lines by stage. It also holds the build order for seven kinds of site, taking over an old property and moving off a second install.

## What does not apply backwards
| Setting | What happens if it is late |
|---|---|
| Data retention | Older event data is already gone from explorations |
| Internal traffic filter | Earlier visits from the team stay in the numbers |
| Key events | An event counts as a key event only from the day it is marked |
| Custom dimensions | Values sent before registration are not reportable |
| BigQuery link | No raw data from before the link |
| Time zone and currency | Old data keeps the old setting |

If the launch is tomorrow, do these six first and the rest next week. Property time zone and currency, retention, one clean install, the key events, the domain list, the BigQuery link.

## Decisions that need thought
**One property or several**

| Situation | Choose |
|---|---|
| Subdomains of one business | One property, one stream |
| Two brands, shared customers, one team | One property, a brand dimension |
| Two brands sold or run apart | Two properties |
| Staging | Its own property, always |
| Client sites at an agency | One for each client, in the client's own account |

**Google Signals**

| Situation | Choose |
|---|---|
| Small site, reports read by segment | Off, or on with demographics kept out of the reports you read by segment |
| Remarketing from GA4 audiences is planned and consent covers it | On |
| Privacy owner has not answered | Off until they do |

**Internal traffic when people work from home**

| Situation | Choose |
|---|---|
| Fixed office address | Address rule |
| Remote team, few people | A staff link that sets a cookie, read by the container to mark the visit as internal |
| Large logged in staff area | Do not tag it with the marketing property |

## Check that data arrives
1. Open the site with the Tag Assistant preview on. One Google tag fires on each page, once.
2. In GA4 open DebugView. Walk the journey and see each planned event arrive with its parameters.
3. Cross a domain boundary. The address gains a `_gl` value and the session does not restart.
4. Complete one test lead or order. The key event shows with the right value and currency.
5. Next day, open the reports. The numbers are there, the team's visits are not, and the top referrers do not include your own domain or a payment provider.

6. Repeat step 2 on a phone and in a second browser.
7. Press reject in a clean profile and confirm the tag behaves as the consent plan says.
8. After seven days, compare leads or orders with the backend. The first month has its own calendar in `references/checks.md`. Hand to `data-reconciliation` if the capture share is under about 85 percent.

## What setups usually miss
- The filter left in Testing.
- The staff who test on phones over mobile data.
- The thank you page of a vendor tool that is not on the domain list.
- A plugin update that adds its own GA4 tag back.
- Site search with an unusual parameter name.
- The 404 template and the maintenance page.
- Key events marked with a slightly different spelling, which never count.
- A BigQuery project whose free trial or card lapses, stopping the export quietly.
- The old property still receiving hits, so two teams quote two numbers.

## Judge the setup
The setup is ready when the first five lines hold. If the launch cannot wait, consent and the settings that cannot be fixed later come first and the rest is listed as open. Other links and access can follow with a date.

| Part | Holds when |
|---|---|
| Install | One tag, every template, one view for each load |
| Settings that cannot be fixed later | All six in the table set before launch |
| Key events | From the plan, on success, right counting, seen arriving |
| Domains and referrals | Journey keeps one session, no provider as a source |
| Consent and privacy | Signals tested, redaction on, no personal data |
| Links and access | BigQuery on, right ad account, business owns it |

A line that was not tested does not hold and is listed as open.

## Illustration, one brand and many addresses
Think of a made up software company with a public site, a help centre, a community and a signed in product on different addresses.
- One property, because the same person reads help, compares plans and signs up.
- All addresses on the domain list, or each help visit starts a new session with your own site as its source.
- The signed in product stays out of the marketing property. Daily users would drown the visitors who are deciding.
- `sign_up` is the key event. A help article view is not, however many there are.

## Confirm with the owner, only when it changes the work
- **Which time zone and currency.** Recommend the finance report's.
- **Who holds the two administrator logins.** Recommend two company addresses.
- **Google Signals on or off.** Recommend off until privacy has answered.
- **Is there an old property to keep.** Recommend keeping it read only and noting the switch date.

## Rules that matter
- One install. Two installs double every page view and make engagement look perfect.
- Do not build events in the GA4 interface when the site can send them properly. Interface made events are hard to audit.
- Do not mark a page view or a click as a key event unless it truly means money.
- Write down every setting changed, with the date. The next person will need it.
- Standard reports can take a day or two to settle. Do not judge a launch on the first morning.

## Output format
The settings sheet and the action list are tables. The rest is short bullets.
1. **Brief** in four lines and the site type.
2. **What was found on the site**, with the script output.
3. **Settings sheet.** Setting, where, found, set to, why, who, checked.
4. **Key events and dimensions** to create, with counting method and scope.
5. **Domain list, unwanted referrals, internal rules.**
6. **Arrival checks**, each with what was seen, or not checked.
7. **Lost for good.** What was set late, in plain words.
8. **Actions.** Number, action, who, effort, effect of waiting.
9. **What does not hold and still open.**

When a source is missing, print it. `skipped: admin access, not given. Sheet lists target values only.`

## Done means
Every row of the sheet has a value and a date, every line of the stage checks is ticked or marked not checked, all eight arrival checks are seen or marked, the first five lines of the judgement hold, the launch date is annotated, and someone at the business can log in as administrator.

## Related skills
- Before. `measurement-plan`, for events and dimensions.
- With. `gtm-setup` for the tags, `consent-mode` for the banner, `ecommerce-tracking` for stores.
- After. `utm-tracking` for links, `ga4-bigquery` once tables arrive, `ga4-audit` after a month with this sheet as the baseline.

## Limits
Menu names and limits are those of standard GA4 properties as read in Google's help pages on 26 December 2026, and Google moves menus often, so describe the setting as well as the path. Say which checks were run and which were not. This skill does not change a live property. It returns the sheet for a person to apply.
