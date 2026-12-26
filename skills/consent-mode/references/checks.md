# Consent wiring checks

The twelve tests in `references/tests.md` show whether the result is right. These lines find why, and cover what a browser test cannot show, such as decisions, vendors and upkeep. Record each id as `pass`, `fail`, `na` or `unchecked`, for each region tested, with the request, setting or document seen.

This is technical work, not legal advice. No line here says what the law asks. Where a decision is needed, the line says who makes it.

## Contents
Where the rules are read. Decisions O1 to O8. Inventory I1 to I9. Default D1 to D8. Update U1 to U9. Tags in the container T1 to T9. Tags outside it X1 to X8. Banner behaviour B1 to B9. Server and offline copies S1 to S6. Upkeep M1 to M7. By site. By banner setup. Reading the gap after launch. Fix methods. Moving to another banner tool.

## Where the rules are read
Give the owner these places to read, not a summary of them.
- **What visitors must be asked.** The official site of the data protection or privacy regulator in each country the business serves, and the business's own counsel.
- **What Google asks of sites that use its ad and measurement products.** Google's own consent policy and consent mode help pages.
- **What each other platform asks.** The business terms and the consent help page of Meta, LinkedIn, TikTok, Microsoft and the rest in use.
- **What the banner tool can do.** Its own help pages, for the version installed.

Write the page, the date it was read and who read it beside the decision. If someone quotes a rule in a meeting, ask for the page.

## Decisions
- [ ] **O1. The regions to be asked are written down.** Fault, "everyone in Europe, I think". Fix, a list of countries from the privacy owner, with a date.
- [ ] **O2. Someone is named as the owner of the decision.** Fault, the agency chose. Fix, a name inside the business.
- [ ] **O3. Basic or advanced is a decision.** Fault, the template's default setting decided it. Fix, show the owner the two columns in the skill and note the answer.
- [ ] **O4. Closing the banner has a written meaning.** Fault, the X grants consent and nobody knew. Fix, the owner decides, then test 8.
- [ ] **O5. Scrolling and moving on have a written meaning.** Fault, a scroll sends an update. Fix, switch it off until the owner says otherwise.
- [ ] **O6. How long a choice lasts is written.** Fault, the tool's default is unknown. Fix, read it in the tool, let the owner set it.
- [ ] **O7. Regions with no banner have a written default.** Fault, denied for all with no way to grant, or granted for all by accident. Fix, one line for each region group.
- [ ] **O8. Visitors whose region is unknown have a default.** Fault, a private network user falls through to granted. Fix, treat as the strictest group unless the owner decides otherwise.

## Inventory
- [ ] **I1. The list comes from the browser.** Load six page types with everything accepted and list every host called. Fault, the list comes from memory or from the tool's scan alone. Fix, compare both.
- [ ] **I2. Each host has a name, a purpose and an owner.** Fault, a host nobody can explain. Fix, block it until claimed, with a yes.
- [ ] **I3. Each cookie and storage key is matched to a tag.** Fault, only cookies are listed and browser storage is forgotten. Fix, read both in the storage panel.
- [ ] **I4. Category reflects what the tag does today.** Fault, an analytics tool with remarketing switched on. Fix, turn it off, or move the tag.
- [ ] **I5. "Necessary" is short.** Fault, chat, video and testing tools placed there for ease. Fix, ask the owner about each and note the reason.
- [ ] **I6. The banner's public list matches.** Fault, vendors that left two years ago, or new ones missing. Fix, correct the list.
- [ ] **I7. The privacy page and the banner agree.** Fault, different vendors or purposes. Fix, tell the owner. Do not write legal text for them.
- [ ] **I8. Tags that load other tags are opened.** Fault, one ad script calls four partners. Fix, list what it loads and gate the parent.
- [ ] **I9. Apps, help centre, careers site and landing pages are included.** Fault, only the main site was scanned. Fix, one row for each property.

## Default
- [ ] **D1. It is the first consent event on every template.** Fault, right on the home page and missing on the landing page tool. Fix, a shared snippet.
- [ ] **D2. All four signals are named.** Fault, two are missing. Fix, add them.
- [ ] **D3. It is above the container and above any pasted Google tag.** Fault, a plugin inserts its script higher. Fix, change the plugin's position or remove it.
- [ ] **D4. Narrow regions and the general rule both exist.** Fault, a region rule alone, so the rest of the world has no default. Fix, add the general one.
- [ ] **D5. The region is spelt as the platform asks.** Fault, a country name where a code is needed. Fix, copy the form from the help page.
- [ ] **D6. Only one thing sets the default.** Fault, code in the page and the template both do, with different values. Fix, keep one.
- [ ] **D7. The wait suits the banner.** Time the banner on a slow phone. Fault, the choice arrives after the wait ends, so the first view is sent as denied. Fix, a faster banner first, a longer wait second.
- [ ] **D8. Cookieless signals and link passing options are known.** Fault, switched on by a copied snippet. Fix, read each option, keep it only with the owner's yes.

## Update
- [ ] **U1. It arrives on the same page.** Fault, after a reload. Fix, the tool's callback.
- [ ] **U2. It names each signal for each choice.** Accept, reject, each category. Fault, accept sends two of four. Fix, the category mapping.
- [ ] **U3. Saving with nothing ticked sends denied.** Fault, no update at all, which looks the same until a default is granted. Fix, send it.
- [ ] **U4. The returning visitor's choice is applied before the first hit.** Fault, the first request on every page is denied, the second granted. Fix, read the saved choice in the page head.
- [ ] **U5. It is sent once for each choice.** Fault, five updates on one click, each waking the tags. Fix, one listener.
- [ ] **U6. Withdrawal sends denied for what was withdrawn.** Fault, the banner saves it and sends nothing. Fix, the same callback on change.
- [ ] **U7. App routes keep the state.** Fault, a route change sets the default again. Fix, set it once for each full load.
- [ ] **U8. The second domain knows the choice, or asks.** Fault, it assumes granted. Fix, the tool's cross domain option, or its own banner.
- [ ] **U9. Tests in every language pass.** Fault, a translated button has another id and its listener is dead. Fix, bind by action, not by text.

## Tags in the container
- [ ] **T1. Each tag shows a consent setting that was chosen.** Fault, "not set". Fix, the overview screen, tag by tag.
- [ ] **T2. Vendor tags ask for the signals that match their purpose.** Fault, a pixel that asks for analytics only. Fix, the ad signals.
- [ ] **T3. Google tags are not blocked twice.** Fault, an added requirement in advanced mode, so nothing is sent and the mode chosen is not the mode running. Fix, match the settings to O3.
- [ ] **T4. A held tag fires once after accept.** Fault, never, or twice with the page load trigger. Fix, one trigger group that waits for both.
- [ ] **T5. Conversion tags on the last page work for a late yes.** Fault, accept on the thank you page and the sale is lost. Fix, fire on the update there too, with the same once only guard.
- [ ] **T6. Custom HTML has a requirement.** Fault, forgotten since it has no vendor name. Fix, open each one.
- [ ] **T7. Variables do not read ad cookies before consent.** Fault, a click id is stored on landing for everyone. Fix, hold it in the page, write it after the yes.
- [ ] **T8. The banner's own tag has no requirement.** Fault, it waits for itself. Fix, remove it from that tag only.
- [ ] **T9. Imported containers were re checked.** Fault, a recipe brought its own settings. Fix, T1 for each new item.

## Tags outside it
- [ ] **X1. The theme and plugins load nothing early.** Fault, a pixel in the header setting. Fix, move it into the container or use the banner's blocking.
- [ ] **X2. Store apps obey the store's consent setting.** Fault, an app loads its own script. Fix, the app's setting, or ask its maker.
- [ ] **X3. Videos wait for a click.** Fault, the player calls out on load. Fix, a picture that loads the player on click, or the player's privacy option, tested.
- [ ] **X4. Maps wait or are replaced.** Fault, a call on load on every contact page. Fix, as X3, or a plain picture with a link.
- [ ] **X5. Fonts and libraries are known.** Fault, called from another company's host. Fix, host them yourself, which is faster too.
- [ ] **X6. Chat loads on demand.** Fault, it sets an id for every visitor. Fix, a button that loads it.
- [ ] **X7. Forms from other tools bring no tracker.** Fault, the CRM's script identifies visitors on load. Fix, its consent option, or a plain form.
- [ ] **X8. Old pages are opened.** Take five from years back. Fault, a pasted script from an old campaign. Fix, search the content for `<script`.

## Banner behaviour
- [ ] **B1. It shows on every entry page, in every asked region.** Fault, missing on campaign pages. Fix, install there too.
- [ ] **B2. It works with a keyboard and a screen reader.** Fault, the page is trapped behind it. Fix, focus moves in, order is right, Escape does what O4 says.
- [ ] **B3. It fits a small phone.** Fault, the reject option is below the fold or covered. Fix, show both, and tell the owner where they differ in weight.
- [ ] **B4. It does not hide the checkout or a form button.** Fault, sales fall on phones after launch. Fix, move it.
- [ ] **B5. The way back to settings is on every page.** Fault, no link. Fix, the footer.
- [ ] **B6. No box is ticked before the visitor acts.** Fault, found ticked. Fix, tell the owner, since it is their decision and their risk.
- [ ] **B7. It loads fast and does not shift the page.** Fault, it arrives after three seconds. Fix, load it early, reserve its space.
- [ ] **B8. The site works after reject.** Cart, login, video, search. Fault, something needs a blocked script. Fix, recategorise with the owner, or repair the site.
- [ ] **B9. A script blocker does not break the site or grant anything.** Fault, no banner and tags fire. Fix, denied until told otherwise.

## Server and offline copies
- [ ] **S1. The server container reads the consent state sent to it.** Fault, all events are forwarded to ad platforms. Fix, a condition on each server tag.
- [ ] **S2. Events sent from the store's backend read a stored choice.** Fault, none is stored on the order. Fix, save it with a time.
- [ ] **S3. Uploads of leads or sales are filtered.** Fault, all rows. Fix, a consent column.
- [ ] **S4. Audience lists drop people who withdraw.** Fault, added once, kept for ever. Fix, a regular refresh.
- [ ] **S5. Store apps with their own server link are included.** Fault, the browser is silent and the app still sends. Fix, its setting.
- [ ] **S6. Match data is absent after reject.** Fault, a hashed email in a request. Fix, stop it at the tag.

## Upkeep
- [ ] **M1. A new tag cannot go live without a category.** Fault, marketing adds a pixel in an hour. Fix, a line in the publishing checklist.
- [ ] **M2. The short five tests run each month and after each release.** Fault, last tested at launch. Fix, a calendar entry with a name.
- [ ] **M3. Accept, reject and ignore shares are logged weekly.** Fault, no history. Fix, export from the tool.
- [ ] **M4. A change in the banner is annotated.** Fault, a redesign lifts accept and is read as growth. Fix, a note in GA4 and in reports.
- [ ] **M5. The proof is kept.** Test sheet, date, versions, decision. Fault, nobody can show what was live in June. Fix, a folder the business owns.
- [ ] **M6. The tool's licence and page limit are known.** Fault, the plan ran out and the banner stopped. Fix, a renewal date with two people on it.
- [ ] **M7. Platform messages are read.** Fault, a warning about consent signals sat for months. Fix, one person reads the ad account's notices.

## By site

| Site | Run first | The usual surprise |
|---|---|---|
| Online store | X2, S5, T5, U8 | An app sends orders from the server for people who said no |
| Publisher | I8, X3, X8 | One ad script brings dozens of others |
| Lead generation | X7, T7, B4 | The form tool tracks before the form is touched |
| Subscription software | U7, U8, I9 | The app and the marketing site hold different choices |
| Several countries | D4, D5, U9, O8 | One language's banner is not wired |
| Local business on a site builder | X1, X4, D1 | The builder's own analytics ignores the banner |
| Clinics, money, legal help, children | O2, I2, S6 | The page address alone reveals something. Ask the privacy owner before any vendor is added |

## By banner setup
- **Template in tag manager.** Check it is on Consent Initialization, that its categories are mapped, and that no second script from the same tool sits in the theme.
- **Script with auto blocking.** It works by finding known scripts. Test unknown ones and scripts added by other scripts. Check it is the first script in the head.
- **Built into the store or site builder.** Check which apps honour it and what the container receives.
- **Made in house.** Check U4, U6 and B9 first. They are the ones usually forgotten.

## Reading the gap after launch
1. Take four weeks of backend orders or leads and the GA4 count.
2. Work out the share GA4 caught before launch and after.
3. Compare the fall with the share who did not accept, for the same region.
4. About equal, within roughly 10 points. The wiring is doing its job.
5. Far larger. People who said yes are lost. Look at U1, U4, T4 and D7.
6. Far smaller. Something still fires without a yes. Look at I1, X1 and D6.
7. Split by device. A gap on phones only points to B3 or D7.

## Fix methods, smallest first
1. **Signals missing.** Add the names to default and update in one release. Proof, the preview's consent tab shows four.
2. **Order.** Move the default to the top of the head. Proof, `scripts/check_consent.py` and test 1.
3. **Requirement missing.** Set it for each vendor tag. Proof, test 3 with no filter on the log.
4. **Late yes.** Add the consent event trigger with a once only guard. Proof, accept after 20 seconds and count one.
5. **Embedded content.** Click to load. Proof, no call before the click.
6. **Tags outside.** Move one vendor a week into the container and remove the old copy the same day. Proof, one request, after accept only.
7. **Stored choice for the backend.** A field with the choice, its time and its version on the order or lead. Proof, an order placed after reject sends nothing.
8. **Needs approval.** Any region, default, category, mode or vendor change.

**When a vendor fires before a needed choice on a live site.** Tell the owner the same day, with the request as proof. Offer to pause that tag at once with their yes. Do not wait for the report. Do not estimate the legal effect.

## Moving to another banner tool
1. Run the twelve tests on the old tool and keep the sheet.
2. Export its categories, vendors, texts and accept shares.
3. Ask the owner whether visitors will be asked again. Old choices often do not carry over.
4. Build on staging with the same mapping, then run all twelve tests.
5. Switch in one release. Two tools together both send updates.
6. Remove the old script, its template and any variable that reads its cookie.
7. Annotate, and compare accept shares for four weeks.
