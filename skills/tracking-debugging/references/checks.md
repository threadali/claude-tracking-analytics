# Checks by what is being tracked

The symptoms file starts from what went wrong. This one starts from what is being tracked, and is used in three moments. When no symptom fits, when a fix has to be proven, and when someone asks for a clean bill before a launch. Record each id as `pass`, `fail`, `na` or `unchecked`, with the time of the action and what was seen.

## Contents
Bench B1 to B7. Page views V1 to V8. Clicks and forms F1 to F10. Embedded tools E1 to E5. Purchases S1 to S7. Identity and source I1 to I8. Other vendors O1 to O6. Property G1 to G8. After the fix A1 to A6. By site. Faults that come and go. What evidence to keep. Fix methods. Asking a developer.

## Bench
- [ ] **B1. The profile is clean.** New profile, no extensions, no saved consent. Fault, your own blocker is the finding. Fix, start again.
- [ ] **B2. The network blocks nothing.** Fault, an office network or a DNS filter stops the hits for everyone in the building. Fix, repeat on a phone's own connection.
- [ ] **B3. The log is preserved and the filter is right.** Fault, the log empties at each page, so the key hit is never seen. Fix, preserve log on, then filter on `collect`.
- [ ] **B4. A second look uses no filter.** Fault, the hit goes to your own server host and the filter hides it. Fix, search the log for the measurement ID.
- [ ] **B5. You are on the live address.** Fault, staging, a preview theme or an editor view. Fix, copy the address from a customer's link.
- [ ] **B6. One action, one note.** Time, action, expected. Fault, ten clicks and a pile of hits. Fix, clear and repeat one at a time.
- [ ] **B7. The fault is seen without preview too.** Fault, only seen in preview, where caches and delays can differ. Fix, repeat in a normal window.

## Page views
- [ ] **V1. One load gives one `page_view`.** Fault, none. Fix, the snippet, consent, then the ID.
- [ ] **V2. It is never two.** Fault, two with one `cid`. Fix, find the second sender. Theme, plugin, store app, or a second tag in the container.
- [ ] **V3. Route changes on an app count once each.** Click three menu items, count three. Fault, none, or two each. Fix, one method only, the built in history option or a push.
- [ ] **V4. The title and address belong to the new page.** Read `dt` and `dl`. Fault, the last page's title. Fix, send after the title has changed.
- [ ] **V5. Filters, tabs and anchors do not count as pages.** Fault, each colour filter adds a view. Fix, decide which changes are pages and limit the trigger.
- [ ] **V6. The address carries nothing private.** Fault, an email or a reset token in `dl`. Fix, remove it at the source and treat what was sent as a data incident for the owner.
- [ ] **V7. Error pages say so.** Fault, broken links hide among normal views. Fix, a page type or a title that names the error.
- [ ] **V8. Pages outside the main template are covered.** Landing page tool, blog on a subdomain, help centre, account area. Fault, one has no tag. Fix, add it, then check the domain list.

## Clicks and forms
- [ ] **F1. A send with a missing field sends no event.** Fault, one leaves. Fix, move the trigger to success.
- [ ] **F2. A good send gives one event.** Ask before sending. Fault, none, or two. Fix, the symptoms file, first two blocks.
- [ ] **F3. The Enter key works.** Fault, a click trigger misses it. Fix, the success push.
- [ ] **F4. Each copy of the form works.** Header, footer, popup, phone layout. Fault, one is silent. Fix, the same push from each, with a `form_name`.
- [ ] **F5. A second form in the same visit has its own values.** Fault, the first form's name is repeated. Fix, push all keys each time.
- [ ] **F6. Three quick clicks give one event.** Fault, three. Fix, the site disables the button after the first.
- [ ] **F7. A link that leaves the page is counted.** Fault, the page goes first. Fix, let the tag wait for the link, or read the click on your own redirect.
- [ ] **F8. Tap to call and mail links are named as clicks.** Fault, called leads. Fix, rename in the plan and take them out of key events.
- [ ] **F9. Downloads and outbound links are not sent twice.** Fault, enhanced measurement and a tag both send one. Fix, keep one.
- [ ] **F10. Spam does not count.** Fault, a form with no check sends events for bots. Fix, fire after the spam check passes.

## Embedded tools
- [ ] **E1. The frame's owner is known.** Read the frame's address in the page. Fault, a click trigger built for content that belongs to another site. Fix, the vendor's own callback.
- [ ] **E2. The message from the frame is heard.** Listen in the console for `message` events, then act in the tool. Fault, nothing arrives. Fix, ask the vendor for a webhook or a redirect to a page of yours.
- [ ] **E3. The sender is checked.** Fault, any site could trigger your event. Fix, compare `event.origin` with the vendor's host.
- [ ] **E4. The tool does not carry your tag as well.** Fault, the measurement ID typed into the vendor's settings plus your own listener. Fix, one of them.
- [ ] **E5. Video and chat events mean something.** Fault, autoplay counts as a start. Fix, count a play by the visitor, or progress past a point.

## Purchases
- [ ] **S1. The confirmation sends one `purchase`.** Fault, none for one payment method. Fix, `ecommerce-tracking`, the redirect section.
- [ ] **S2. Reload and the email link send none.** Fault, a repeat. Fix, a push printed once for each order.
- [ ] **S3. `value` matches the order to the cent.** Fault, a round multiple. Fix, minor units, quantity, or tax.
- [ ] **S4. Currency is on the hit.** Read `cu`. Fault, missing. Fix, from the order.
- [ ] **S5. The id is the store's.** Fault, a session or cart number. Fix, the order number customers see.
- [ ] **S6. Items are filled.** Fault, an empty list since the cart was cleared first. Fix, from the order.
- [ ] **S7. The source survives payment.** Compare `sid` before and after. Fault, a new session with the provider as referrer. Fix, unwanted referrals, then test with a real return.

## Identity and source
- [ ] **I1. `cid` stays the same through the visit.** Fault, a new one on each page. Fix, look for cookies that cannot be set, a consent state that changes, or a wrong cookie domain.
- [ ] **I2. It stays the same tomorrow.** Fault, every visit is new. Fix, read the cookie's life in the storage panel and ask what shortens it.
- [ ] **I3. It crosses to the second domain.** Fault, two values. Fix, the domain list on both, then the redirect that drops `_gl`.
- [ ] **I4. Campaign tags are in the first hit.** Fault, gone before the tag loads. Fix, the redirect, or a script that tidies the address too early.
- [ ] **I5. The referrer is the real one.** Read `dr`. Fault, your own site or a testing tool. Fix, tag the page between, or exclude the tool's redirect.
- [ ] **I6. Internal links carry no campaign tags.** Search the page source for `utm_`. Fault, any. Fix, remove and use a promotion event.
- [ ] **I7. The user id is set only after login, and never an email.** Fault, a shared value such as `0` or `null` as text. Fix, leave it out until known.
- [ ] **I8. Log out clears it.** Fault, two people on one computer become one. Fix, unset it on log out.

## Other vendors
- [ ] **O1. The vendor's own test tool sees the event.** Fault, a request leaves and the vendor rejects it. Fix, read the reason in its tool.
- [ ] **O2. The account id is the business's.** Fault, a past agency's. Fix, ask who owns it before touching it.
- [ ] **O3. It fires from the same trigger as GA4.** Fault, two definitions of a lead. Fix, one trigger.
- [ ] **O4. Its consent rule is set.** Fault, it fires after reject. Fix, `consent-mode`.
- [ ] **O5. Its base script came first.** Fault, an error such as "is not defined" in the console. Fix, order them.
- [ ] **O6. Its script does not break the page.** Fault, an error that stops the form itself. Fix, pause it now with a yes from the owner, then repair.

## Property
- [ ] **G1. DebugView shows the event with its parameters.** Fault, request seen, event not. Fix, check the ID, then the device chosen at the top of the screen, then analytics consent, since events sent without it do not show there.
- [ ] **G2. No rule rewrites it.** Fault, a create or modify rule from an old project. Fix, list the rules and ask.
- [ ] **G3. No filter takes it out.** Fault, your office address is excluded, so tests vanish. Fix, test from another network.
- [ ] **G4. Text parameters have a registered dimension.** Fault, `(not set)`. Fix, register and give the date.
- [ ] **G5. The name is within the rules.** Letters, numbers, underscores, not a reserved name. Fault, the event never shows in reports. Fix, the lint script in `measurement-plan`.
- [ ] **G6. Key event is set on the exact spelling.** Fault, set on `Lead`, sent as `generate_lead`. Fix, mark the live one.
- [ ] **G7. The report is wide enough.** Fault, a filter, a comparison or a short date range left on. Fix, open a fresh exploration.
- [ ] **G8. Enough time has passed.** Fault, called missing after an hour. Fix, DebugView today, reports after two days.

## After the fix
- [ ] **A1. The original fault was repeated and is gone.** Same steps, same browser. Fault, tested another way. Fix, repeat the written steps.
- [ ] **A2. The opposite case still behaves.** A failed send still sends nothing. Fault, the fix fires too often. Fix, narrow it.
- [ ] **A3. Neighbours still work.** Everything sharing the trigger, variable or template. Fault, a second event fell silent. Fix, roll back and separate them.
- [ ] **A4. Accept and reject still behave.** Fault, the new tag has no consent rule. Fix, set it before leaving.
- [ ] **A5. The live version is the tested one.** Fault, a workspace was never published. Fix, publish with a yes.
- [ ] **A6. The count is right on the next full day.** Compare with the backend. Fault, still off by the same share. Fix, there is a second cause. Go back to link 1.

## By site

| Site | Run first | Where the second copy usually lives |
|---|---|---|
| WordPress | V2, F2, B7 | An SEO, form or analytics plugin |
| Hosted store | S1, S7, V8 | The store's app or its customer events area |
| Site builder | F1, E1, V1 | The builder's own analytics field |
| Single page app | V3, V4, F5 | The history option beside a push |
| Two domains | I3, I4, S7 | The booking or payment vendor's settings |
| App web views | I1, I5, V8 | The app's own analytics |
| Landing page tool | V8, F4, I5 | The tool's integration screen |

## Faults that come and go
1. **Count the failures.** Do it twenty times and write how many failed. "Sometimes" becomes 6 in 20, and a fix can be judged.
2. **Slow it down.** Throttle the network in the browser's tools. If failures rise, it is a race between two scripts.
3. **Speed the visitor up.** Act before the page has finished loading. If the event is lost, the listener is added late.
4. **Change the cache state.** First visit against second. A fault only on the first points to loading order.
5. **Read the errors.** A script error from any vendor can stop the code after it.
6. **Compare two network logs**, one good and one bad, side by side. The first line that differs is the lead.
7. **Fix the order, not the delay.** A timer of two seconds hides the race and loses fast visitors.

## What evidence to keep
- The steps, numbered, with browser, device, address and time.
- For each link, one line of what was seen. The push, the preview event, the request fields `en`, `tid`, `gcs`, and the DebugView entry.
- A picture of the preview condition with its red cross, if there was one.
- The container version before and after.
- No cookies, no contact data, no full network log.

## Fix methods, smallest first
1. **Setting.** Publish, register, change a list. Minutes. Proof, the same test again.
2. **Trigger condition.** Change one, test the case that should fire and the near miss that should not.
3. **Second sender.** Find it, tell its owner, turn off its tracking option, not the whole plugin. Proof, one request.
4. **Loading order.** Consent and page data, then container, then vendors. Purge the cache. Proof, a throttled first visit.
5. **Success push.** Developer adds it. Run old and new side by side on staging, swap, pause the old. Proof, F1 and F2.
6. **Server route.** Only if the browser cannot see the outcome at all. `server-side-tracking`.
7. **Needs approval.** Any publish, any test that reaches staff, any pause of a tag that ads bid on.

**If a fix makes it worse.** Publish the version before it, say so, write what was learned. Do not stack a second fix on the first.

## Asking a developer
Say what should happen, not which file to change.
- **What.** "When the server accepts the quote form, push this object once."
- **The object**, with real example values and types.
- **When not.** Validation error, double click, page reload.
- **Where.** Each page or component that has the form.
- **How it will be tested.** F1, F2, F5 and F6, on staging, by a named person.
- **By when, and who publishes the container change that goes with it.**
