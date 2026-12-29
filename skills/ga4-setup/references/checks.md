# GA4 setup checks, by stage and by site

`references/settings.md` says what to set. This file says how to prove each part, what a fault looks like and how to put it right. Tick a line only after seeing the result. Write the date and what was seen beside it.

## Contents
Before anything is created B1 to B8. Install I1 to I10. Settings S1 to S10. Domains D1 to D7. Events and dimensions E1 to E10. Links and access A1 to A7. Build by site. Taking over an old property. Moving from a second install. First month. Fix methods.

## Before anything is created
- [ ] **B1. No property exists already.** Search the live source for any measurement ID and ask who had access before. Fault, a new property beside a working one. Fix, take over the old one and keep its history.
- [ ] **B2. The business owns the account.** Fault, it sits under an agency's or a person's own login. Fix, create or move it under a company login before the first hit.
- [ ] **B3. Every address in the journey is listed.** Walk from an ad to the thank you page and write down each domain in the address bar. Fault, a payment, login or booking domain found after launch. Fix, add it to the list and rerun D1.
- [ ] **B4. The key events are named and agreed.** Fault, "we will see what comes in". Fix, `measurement-plan`, three to five lines are enough to start.
- [ ] **B5. The time zone and currency match the finance report.** Ask for one report and read its header. Fault, the default from whoever clicked first. Fix, set both before the first hit.
- [ ] **B6. Staging has its own property.** Fault, test visits in the live numbers from day one. Fix, a second property and a host lookup.
- [ ] **B7. The person who decides on consent has decided.** Fault, a launch with "accept all" assumed. Fix, a written line on which regions are asked, then `consent-mode`.
- [ ] **B8. The backend can give a daily count.** Orders or leads by day, for the check after seven days. Fault, no record to compare with. Fix, agree the export now.

## Install
- [ ] **I1. One view for each load.** Network tab, filter on `collect`. Fault, two for one `tid`. Fix, remove the plugin, theme or pasted copy.
- [ ] **I2. The ID is right.** Compare it with the stream, character by character. Fault, a look alike or the staging ID. Fix, one constant in the container.
- [ ] **I3. Every template sends.** Home, listing, detail, article, search, cart, checkout, thank you, account, 404, each language, each landing page tool. Fault, one silent. Fix, add the container there.
- [ ] **I4. The first view has the full address.** Arrive with test campaign tags. Fault, the site rewrites the address before the tag reads it, so the campaign is lost. Fix, let the tag run first, or send the original address.
- [ ] **I5. Titles are filled and right.** Fault, empty, or the last page's title on an app that changes routes. Fix, send the view after the title is set.
- [ ] **I6. No optimiser delays the tag.** Load a page, touch nothing for ten seconds. Fault, the request leaves only after a scroll or a tap. Fix, exclude the tag from delay and combine lists.
- [ ] **I7. The console is quiet.** Fault, a blocked host or a script error above the tag. Fix, allow the host or repair the script.
- [ ] **I8. Reject behaves as planned.** Fault, full requests after a refusal. Fix, `consent-mode`.
- [ ] **I9. Phone and a second browser agree.** Fault, a different count. Fix, find the template or script that differs.
- [ ] **I10. Old tags are gone or accounted for.** Fault, retired snippets and a former agency's container. Fix, pause, wait a month, remove with a yes.

## Settings
- [ ] **S1. Retention reads back as the longest offered.** Leave the screen and return. Fault, not saved. Fix, set it again and look at the change history.
- [ ] **S2. The internal rule matches real visits.** Visit from the office on cable and on wireless. Fault, only one of the two carries the mark, since they can use different addresses. Fix, add the second.
- [ ] **S3. The filter is Active, not Testing.** Fault, the most common half finished setting. Fix, a week of testing, then activate with a yes.
- [ ] **S4. Staff outside the office are covered.** Fault, a remote team doing daily checks on a small site. Fix, the staff link that sets a cookie.
- [ ] **S5. Site search records a term.** Search for a made up word. Fault, no term. Fix, enter the site's own parameter name, or push the event where results load by script.
- [ ] **S6. Form interactions are off, or proven.** Use the search box and the newsletter field. Fault, a form event from either. Fix, turn it off.
- [ ] **S7. Route changes are counted by one method.** Fault, both the browser history setting and the app's own push. Fix, choose one.
- [ ] **S8. Redaction is tested.** Open a page with `?email=test@example.com`. Fault, the address arrives whole. Fix, turn redaction on, then remove the value at its source.
- [ ] **S9. Signals and identity were a decision.** Fault, on by default click with nobody's name beside it. Fix, write who decided and why.
- [ ] **S10. Lookback windows fit the buying time.** Fault, a 90 day sale judged on 30 days. Fix, the longest that fits, noted in the sheet.

## Domains
- [ ] **D1. The hand over works on the real button.** Click, do not paste. Fault, no `_gl` on the new address. Fix, add the domain, or decorate a link built by script.
- [ ] **D2. The ids match on both sides.** Compare `cid` and `sid`. Fault, new values. Fix, look for a redirect that drops the query string.
- [ ] **D3. It works back again.** Return from the checkout to the site. Fault, a new session on return. Fix, both domains on the list and both carrying the tag.
- [ ] **D4. No provider earns the sale.** After the first paid orders, read session source for them. Fault, a payment or bank domain. Fix, unwanted referrals.
- [ ] **D5. Each login and email check provider is listed.** Fault, people return from their inbox or a sign in page as new visits. Fix, add the provider, and tag your own emails.
- [ ] **D6. Your own domains are no longer outbound clicks.** Fault, the outbound event fires between your own sites. Fix, the domain list.
- [ ] **D7. Domains you do not control are not promised.** Fault, a vendor page on the list that cannot carry your tag. Fix, take it off and count from the vendor's own export.

## Events and dimensions
- [ ] **E1. Each planned event was seen once in DebugView with its values.** Fault, seen without values. Fix, the variable or its timing.
- [ ] **E2. The key event's name is typed exactly.** Fault, marked with a capital or a plural, so it never counts. Fix, copy the name from the event list.
- [ ] **E3. The failed action sends nothing.** Fault, a lead on a missing field. Fix, a success trigger.
- [ ] **E4. The counting method is set for each.** Once in a session for leads, every event for orders. Fault, left as it came. Fix, set and note the date.
- [ ] **E5. Value and currency arrive as a number and a code.** Fault, text. Fix, the source of the value.
- [ ] **E6. Each custom parameter is registered before launch.** Fault, a month of values nobody can report. Fix, register today and write down the lost dates.
- [ ] **E7. Scope is right.** Event for what happened, user for who they are, item for the product. Fault, a user trait registered as an event value. Fix, make a new one in the right scope.
- [ ] **E8. No dimension holds an id, a time or a full address.** Fault, long reports collapse into `(other)`. Fix, archive it and use the raw export.
- [ ] **E9. No event is made inside the interface at launch.** Fault, a copy nobody will remember. Fix, build it in the container.
- [ ] **E10. No name clashes with one Google already uses.** Fault, a custom event with the name of an automatic one. Fix, rename before launch. The linter in `measurement-plan` finds these.

## Links and access
- [ ] **A1. The raw export has a table for yesterday.** Fault, linked but empty. Fix, look at the billing state, the region and the export type.
- [ ] **A2. The right ad account is linked.** Compare the number with the invoice. Fault, an old agency account. Fix, unlink with a yes, link the right one.
- [ ] **A3. Search Console reports are in the menu.** Fault, linked but invisible to readers. Fix, publish them.
- [ ] **A4. Two people at the business can log in as administrator.** Have each do it. Fault, one is a leaver or a shared inbox nobody opens. Fix, add a second person.
- [ ] **A5. Everyone else has the lowest role that works.** Fault, every agency user is an administrator. Fix, a list for the owner to approve.
- [ ] **A6. The settings sheet is stored where the business can find it.** Fault, in an agency's private folder. Fix, move it.
- [ ] **A7. The launch is annotated.** Fault, next year's reader sees a step and guesses. Fix, date, what changed, who.

## Build by site
Extra work on top of the method, in the order to do it.

**Lead generation**
1. One `generate_lead` with `form_name`, for every form.
2. Phone and email clicks as events, not as key events.
3. Chat and booking tools, each with a success event.
4. Hidden fields for campaign tags, so the CRM can name the source.
5. Seven days on, leads against the CRM, web leads only.

**Online store**
1. Find out where checkout runs and whether your tag may run there.
2. The store events from product view to purchase, one item id throughout.
3. Payment providers on the unwanted referrals list before launch, taken from the payment settings.
4. One test order for each payment method, then cancelled.
5. Refunds, or the words "before refunds" in the report.

**Subscription software**
1. Decide where marketing ends. Usually at the finished sign up.
2. `sign_up` from the server, new accounts only, with the sign in method.
3. The product area out of this property, or marked with a login state.
4. The first payment from the billing system, or left to the CRM and said so.

**Publisher**
1. One rule for what a view is, with galleries and endless scroll.
2. Author, section, publish date and member state on every view.
3. Newsletter templates tagged.
4. Registration and paid plan as key events, not reading depth.

**Booking or donation on a vendor's domain**
1. Read what the vendor allows. Tag, integration, webhook or export.
2. With a tag, treat it as a second domain and run D1 to D3.
3. Without one, send `begin_checkout` or `generate_lead` at the hand over, name it an attempt, and count results from the vendor's export.

**Several countries**
1. One property with a country or site value on every event.
2. Currency from the order, never from the site's default.
3. The page type as a value, so translated paths do not break triggers.
4. A consent default for each region.

**A site with an app**
1. Same property, separate streams.
2. The same event names and values on both, checked side by side.
3. A sign in on both with one internal user id, if the privacy owner agrees.

## Taking over an old property
1. Copy every setting into the "found" column before touching one.
2. Export the last thirteen months by day. Sessions, key events, revenue.
3. Run `ga4-audit`. Keep the property if its history can be read with known dates.
4. Start a new one only when the old one belongs to someone who will not hand it over, or holds personal data that cannot stay. Run both for a month and write down the ratio between them.
5. Change collection first, one thing at a time, then settings, then key events.
6. Say in the next report which numbers changed meaning, and on what date.

## Moving from a second install
1. Name the two sources, such as a theme setting and the container.
2. List what each sends. Often the plugin sends store events and the container does not.
3. Build the missing events in the one you keep, sending to the staging property.
4. On one quiet morning, publish the keeper and switch off the other within the same minutes.
5. Count one view for each load on five templates and one test key event.
6. Annotate. Page views fall by about half and engagement rate drops. Tell report readers before they ask.

## First month

| Day | Look at | Act when |
|---|---|---|
| 1 | Realtime, one full journey, the console | Any planned event is missing |
| 2 | Yesterday's reports, hosts, top sources | Own domain, a provider or staging shows |
| 3 | The raw export's first tables | None has arrived |
| 7 | Leads or orders against the backend | The share is under about 85 percent, or above 100 |
| 8 | The internal filter's test mark | Anyone but staff carries it |
| 14 | Unassigned, `(not set)` and twin names | Any above about 5 percent |
| 30 | A short audit, then the review date for access | The audit says no, or not known, for a number you use |

## Fix methods, smallest first
1. **Setting not saved.** Set it, leave, return, read it back.
2. **Provider as a source.** Add the domain. Past sessions stay as they are, so note the date. People who came through the provider before can still be credited to it until the lookback window has passed. Test with a new browser profile.
3. **Dimension missing.** Register it and write down from which date it can be used.
4. **Lead counted twice.** Counting method first, then the double click at the form.
5. **Staff in the numbers.** Rule, a week of testing, Active. Say in reports from which date staff are out.
6. **Template with no tag.** Add the container, not a second pasted tag.
7. **Broken hand over.** Domain list, then the redirect, then links built by script. Test after each.
8. **Wrong time zone with history.** Change at a month end with a yes. Compare whole weeks on each side, never the week that holds the change.
9. **Property in the wrong hands.** Ask for an administrator role first and a move second. Until it is done, the raw export in the business's own project keeps a copy from that day on.
