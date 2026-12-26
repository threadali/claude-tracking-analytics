# Platform build and check sheets

One block for each platform. Build, match, repeat protection, checks and usual faults. Tool names move, so describe the setting to the account holder as well as the path. Confirm each platform's current windows, limits and required fields in its own help pages before writing them in a plan. The merge rules, count settings and limits below were read on the platforms' own help and developer pages on 26 December 2026.

## Google Ads
**Choose the source**

| Situation | Use |
|---|---|
| Store or lead site with the tag manager available | The Google Ads conversion tag, primary |
| Simple site, few conversions, GA4 already clean | Import the GA4 key event, primary, no tag |
| Sale closes offline | Lead tag now, qualified or closed lead imported from the CRM, moved to primary once volume allows |

**Build**
- One conversion action for each outcome, in the category that names it truthfully.
- The Google tag on every page, so the click id survives to the conversion page. Tag Manager needs a separate conversion linker only where no Google tag loads on every page.
- Auto tagging on. Test that one ad click arrives with `gclid` on the final address after every redirect.
- Transaction id from the order number on every purchase. It removes repeats inside one conversion action, never between two actions.
- Enhanced conversions with hashed email or phone, where consent allows and the customer data terms are accepted. Google now has one setting for web and leads, and recommends enhanced conversions for leads over a plain offline import. Uploads are moving to its Data Manager, so read the import page before building one.
- Value and currency from the order. Leads get an agreed fixed value.

**Check**
- [ ] Status says recording, not "no recent conversions", "unverified" or "inactive".
- [ ] One primary for each outcome. Account goals used by campaigns contain only primaries that matter.
- [ ] Count is every for orders, one for leads.
- [ ] The click window covers the usual buying time.
- [ ] Repeat a confirmation page load. The count does not rise.
- [ ] Any campaign with its own goal override is listed.

**Usual faults.** The tag and the import are both primary. Old actions still sit in the account goal. A call extension click counts as a lead at zero seconds. Phone call conversions have no minimum length.

## Meta
**Build**
- Pixel base code once, on all pages. Standard event names spelt as Meta spells them, `Purchase`, `Lead`, `AddToCart`, `InitiateCheckout`, `CompleteRegistration`.
- `value`, `currency`, `content_ids` and `content_type` on store events, with ids equal to the catalogue's.
- The same event name and `event_id` on the browser and server copy of each event, within 48 hours. Meta merges a browser copy with a server copy. It does not merge two browser copies or two server copies, so a reload still counts twice.
- Server events carry the browser id cookie `_fbp`, the click id `_fbc`, address, browser string and any consented hashed contact detail.

**Check**
- [ ] Test events shows browser and server copies, and marks one as deduplicated.
- [ ] Match quality for the money event is read and the missing fields are listed.
- [ ] Event counts for browser and server are close to each other.
- [ ] `content_ids` match the catalogue. The catalogue's own match report shows it.
- [ ] No event carries an unhashed email in a parameter or address.
- [ ] One pixel for each site. The store app and the theme do not both load it.

**Usual faults.** A platform app sends server events with one id while a hand made pixel sends another. `Lead` fires on page load of the form. Automatic event detection adds button clicks nobody asked for.

## LinkedIn
**Build**
- Insight Tag on all pages. Event specific conversions fired on success, not page rules where avoidable.
- `li_fat_id` kept with the lead for the server route.
- With both routes, one conversion rule for the tag and one for the server, both attached to the campaigns, and one event id on both. LinkedIn's developer page says it then drops the server copy and counts the tag's. Some of its help pages describe this differently, so compare the two rules' counts in a test.
- A value for each lead type, in the account's currency.

**Check**
- [ ] The tag shows active for the domain.
- [ ] Each conversion is attached to the campaigns that should use it. A conversion attached to none records nothing useful.
- [ ] Click and view windows are written beside every reported number.
- [ ] Native lead forms and website leads are counted apart.

**Usual faults.** View through conversions reported as leads. A page rule that also matches the form page. Conversions not attached to new campaigns.

## TikTok
**Build**
- Pixel once. Money event named from the standard list. `event_id` shared with the server copy, sent within 48 hours.
- Product ids equal to the catalogue's when shopping ads run.

**Check**
- [ ] Test events shows the event with its parameters.
- [ ] The browser and server copies merge.
- [ ] The attribution window is written beside the number.

**Usual faults.** Click button events chosen as the optimisation goal. Automatic matching switched on without a consent decision.

## Microsoft Ads
**Build**
- UET tag once, on all pages. Event goals fired on success with revenue passed.
- `msclkid` kept with the lead.
- After an import from Google Ads, open each goal and test it. An imported goal still needs a UET tag that feeds it.

**Check**
- [ ] The tag reads as active and the goal as recording.
- [ ] Count setting is all for orders, unique for leads.
- [ ] Consent signals reach the tag where consent is asked for.

**Usual faults.** Destination address goals that match several pages. Goals imported by name that no event feeds.

## Offline outcomes, all platforms
1. Hidden fields on every form for each click id and the campaign tags. Fill them from the first landing address and keep them in first party storage, if consent allows.
2. Save them on the CRM record, with the lead time and consent state.
3. Pick the stage to send back. The earliest one that predicts revenue and happens often enough.
4. Send the click id or hashed contact detail, the time of the stage, the value and a unique id.
5. Upload on a schedule. Daily is ideal. Late uploads can miss the platform's window. Microsoft Ads takes conversions up to 90 days old. Read each platform's limit on its help page.
6. Read the upload's error report each time. A silent rejection looks like a quiet week.
7. Compare accepted rows with CRM rows monthly. Ideally 70 percent or more of ad leads carry an id.
