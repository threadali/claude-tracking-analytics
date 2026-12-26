# Container checks

Use these to review an old container or to sign off a new one. The linter finds what an export can show. Everything here needs someone to open the item, the page or the preview. Record each id as `pass`, `fail`, `na` or `unchecked`, with what was seen.

## Contents
Install N1 to N8. Data layer L1 to L10. Triggers T1 to T12. Tags G1 to G10. Variables V1 to V8. Consent C1 to C6. Control P1 to P8. By site. What each preview screen settles. Cleaning up an old container. Fix methods.

## Install
- [ ] **N1. One container on each page.** Search the source for `GTM-`. Fault, two, and nobody can name the owner of the second. Fix, ask, then pause its tags before removing the snippet.
- [ ] **N2. The snippet is whole.** Compare it with the one in the container's admin screen. Fault, an edited or half pasted copy. Fix, paste it again.
- [ ] **N3. It sits high in the head and once.** Fault, in the footer, or added by both the theme and a plugin. Fix, one place.
- [ ] **N4. Consent default and page data come first.** View source and read the order. Fault, the container above them. Fix, move the two scripts up.
- [ ] **N5. The page never wipes the data layer.** Search the site's scripts for `dataLayer = [`. Fault, found after the snippet. Fix, keep the existing array and push to it.
- [ ] **N6. No optimiser touches it.** Fault, scripts delayed until a tap. Fix, exclude the container and every script that pushes.
- [ ] **N7. Staging cannot reach live properties.** Fault, the same IDs on both. Fix, the hostname guard recipe.
- [ ] **N8. The security policy allows the hosts in use.** Fault, console errors on some templates only. Fix, add the hosts to that template's policy.

## Data layer
- [ ] **L1. Each push matches its contract row.** Event, keys, types. Fault, a key renamed in a release. Fix, correct the site, not the variable, if reports depend on the old name.
- [ ] **L2. The push follows success.** Fault, on submit. Fix, move it into the success callback.
- [ ] **L3. One action, one push.** Fault, two after a second visit to the same route, since the listener was added again. Fix, add it once, or remove it when the view closes.
- [ ] **L4. Types hold.** Read the push in the console. Fault, `"150"` in quotes, `"1,200.00"`, `null`. Fix, at the source.
- [ ] **L5. Values belong to this event.** Send form A, then form B. Fault, B carries A's name. Fix, push all keys every time and reset the ones that do not apply.
- [ ] **L6. The store object is cleared before each store push.** Fault, items from the last product in the next event. Fix, push `ecommerce: null` first.
- [ ] **L7. No personal data.** Search all pushes for an at sign, a phone shape and a name. Fault, a plugin pushes the whole customer record. Fix, turn that option off.
- [ ] **L8. Page data comes before the first view.** Fault, page type or member state arrives after the view was sent. Fix, move it above the snippet.
- [ ] **L9. Nested keys are read with their path.** Fault, `currency` read where the site pushes `ecommerce.currency`. Fix, the full path.
- [ ] **L10. The contract is written down and dated.** Fault, it lives in one developer's memory. Fix, store it beside the code.

## Triggers
- [ ] **T1. Every money event sits on rung 1 or 2.** Fault, a click. Fix, the ladder in the skill.
- [ ] **T2. Custom event names match exactly.** Fault, capitals, a trailing space or a regex box left ticked. Fix, copy from the push.
- [ ] **T3. Page conditions are narrow.** Fault, "contains /thank" matches a child page or a query string. Fix, equals on the path.
- [ ] **T4. Regex is escaped and anchored.** Fault, `shop.com` also matches `shopXcom`. Fix, `^shop\.com$`.
- [ ] **T5. Click triggers survive a redesign.** Fault, matched by button text or a style class. Fix, a tracking attribute agreed with the developer.
- [ ] **T6. The click lands on the right element.** Click the icon inside the button. Fault, nothing, since the icon was clicked and not the link. Fix, a link click trigger, or a condition that covers children.
- [ ] **T7. Both versions of a button are covered.** Phone and desktop. Fault, one is hidden and untracked. Fix, one attribute on both.
- [ ] **T8. Translated pages fire too.** Fault, a condition on English text or paths. Fix, a page type value.
- [ ] **T9. Visibility triggers count once.** Fault, a banner that fires at each scroll past. Fix, once for each page.
- [ ] **T10. Exceptions still make sense.** Fault, a blocking trigger from an old campaign hides a new page. Fix, remove it with a note.
- [ ] **T11. Two triggers on one tag are both meant.** Fault, page load plus history change. Fix, one.
- [ ] **T12. Timers and scroll depth have a use.** Fault, thousands of events a day nobody reads. Fix, pause.

## Tags
- [ ] **G1. One Google tag for each destination.** Fault, a second with the ID typed in. Fix, the constant, one tag.
- [ ] **G2. One tag for each event name.** Fault, twins on the same trigger. Fix, pause the copy.
- [ ] **G3. Parameters map to filled variables.** Open the tag in preview and read the values, not the names. Fault, `undefined`. Fix, L8 or V1.
- [ ] **G4. The same trigger feeds analytics and ads.** Fault, GA4 on success and an ad tag on click, so their totals never agree. Fix, one trigger.
- [ ] **G5. Custom HTML is known.** Who asked, what it loads, whether it is still paid for. Fault, nobody knows. Fix, pause for a month.
- [ ] **G6. Custom HTML cannot fire twice.** Fault, a script adds a listener on every route change. Fix, fire once for each page, or guard it.
- [ ] **G7. Templates are preferred to pasted scripts.** Fault, a hand made pixel where a maintained template exists. Fix, read the template's permissions, then swap in one version.
- [ ] **G8. Firing limits suit the site.** Fault, once for each page on an app that never reloads. Fix, once for each event.
- [ ] **G9. Sequences and priorities are needed.** Fault, a setup tag that failed and silently stops the main one, which happens when the option not to fire after a failed setup tag is ticked. Fix, remove the sequence unless a reason is written.
- [ ] **G10. Paused tags have a reason and a date.** Fault, twenty with none. Fix, archive list, then remove with a yes.

## Variables
- [ ] **V1. Each holds a value at the event that uses it.** Fault, right on a later event only. Fix, push the value with the event.
- [ ] **V2. IDs live in constants.** Search tags for typed IDs. Fault, one tag keeps the old ID after a change. Fix, replace with the constant.
- [ ] **V3. Lookup tables have a default.** Fault, a new page sends nothing. Fix, a default such as `other`, and a monthly look at how often it appears.
- [ ] **V4. Nothing reads the visible page.** Fault, a price with a symbol and a comma. Fix, a push.
- [ ] **V5. Custom scripts return a value every time.** Fault, an error when an element is missing, which can stop the tag. Fix, a safe default.
- [ ] **V6. Cookies are read only with a reason.** Fault, a variable that reads another vendor's cookie. Fix, ask and note.
- [ ] **V7. Address parts are cleaned.** Fault, the full address with tokens passed as a parameter. Fix, the path only.
- [ ] **V8. No twins.** Fault, three variables for one key. Fix, move tags to one, then remove the rest with a yes.

## Consent
- [ ] **C1. The default is set before any tag.** Read the first consent event in preview. Fault, it arrives after the Google tag. Fix, the consent initialisation trigger or code above the snippet.
- [ ] **C2. The update arrives on the same page.** Fault, only after a reload. Fix, the banner's callback.
- [ ] **C3. Every vendor tag has its requirement.** Fault, "not set" on a pixel. Fix, set it, then test reject.
- [ ] **C4. Tags that were held fire once after accept.** Fault, never, or twice. Fix, one trigger on the consent update.
- [ ] **C5. Withdrawing works.** Change the choice from the footer link. Fault, tags go on. Fix, the banner's change event.
- [ ] **C6. The banner itself is not in a tag that needs consent.** Fault, the banner waits for the choice it is meant to ask for. Fix, take the requirement off that one tag only.

## Control
- [ ] **P1. Two or three people can publish.** Fault, everyone. Fix, a list for the owner.
- [ ] **P2. The business holds an administrator role.** Fault, only an agency. Fix, add one before anything else.
- [ ] **P3. The live version is the one you reviewed.** Compare numbers before and after. Fault, someone published in between. Fix, export again.
- [ ] **P4. No stray workspace.** Fault, half finished edits waiting. Fix, ask their author, then publish or discard with a yes.
- [ ] **P5. Versions carry a name, a reason and a requester.** Fault, ten versions with blank names. Fix, from the next one on. Do not rewrite old ones.
- [ ] **P6. Notes and folders help.** Open five tags at random. Fault, you cannot tell who wants them. Fix, a note on each.
- [ ] **P7. An export is kept outside the tool.** Fault, no copy. Fix, export after each publish.
- [ ] **P8. Weight is watched.** Count tags that fire on every page and time a page with and without the container. Fault, vendors nobody uses slowing every visit. Fix, pause the unused, limit the rest to their pages.

## By site

| Site | Run first | Typical trap |
|---|---|---|
| WordPress | N3, N6, L7 | A plugin adds its own container, pushes customer details, and a cache plugin delays both |
| Hosted store | N1, L6, G2 | The theme is tagged and the checkout is not, while the store's own app sends the same events |
| Site builder | T1, T3 | No code access, so the thank you page is the best signal |
| Single page app | L3, L5, G8, T11 | Old values and doubled listeners after the second route |
| Several sites in one container | N7, T8, V3 | One team's change breaks another's site |
| Landing page tool | N1, N4, T7 | The tool strips or delays scripts, and its forms report in their own way |

## What each preview screen settles
- **The event list on the left.** Order. Consent first, page data second, container loaded third. L8, C1, N4.
- **Tags Fired.** Count for each action. L3, G2, T11.
- **Tags Not Fired, then the tag, then the red cross.** The exact condition that failed. T2, T3, C3.
- **Variables, with the right event selected.** V1, G3, L5. The most common misreading is looking at the summary or the last event.
- **Data layer after this event.** What the site has pushed so far. L1, L4, L6.
- **Consent.** The default, the update and the state at that moment. C1, C2.

Preview settles none of these. Whether the version is live, whether the request left, whether GA4 kept it.

## Cleaning up an old container
Do it in five versions, each with one subject, a few days apart. Never in one evening.
1. **Look.** Export, lint, run the checks. Fill keep, fix, pause or ask for each item. Change nothing.
2. **Stop the harm.** Doubled Google tags, twin events, personal data. These change numbers, so annotate.
3. **Pause the unknown.** One version, with a list of what was paused and who was asked. Wait a month.
4. **Repair triggers.** Move money events up the ladder. Send old and new side by side to the staging property for a week, compare, then swap.
5. **Tidy.** Names, folders, notes, constants. No change in behaviour, so any change in numbers afterwards is a mistake.
6. **Remove**, with a yes, what stayed paused with no complaint.

Hand over with three files. The export before, the export after, and the decision list.

## Fix methods, smallest first
1. **Twin tag.** Pause the one with fewer parameters. Preview shows one tag on the event.
2. **Loose condition.** Change contains to equals. Test the right page and a near miss.
3. **Typed ID.** Replace with the constant. The request shows the same `tid` as before.
4. **Value too early.** Ask for the key inside the event's own push. A timer only moves the fault to slow phones.
5. **Click to success.** Developer adds the push, build the new trigger, compare a week, swap, pause the old one.
6. **Second container.** List its tags, rebuild those worth keeping, pause its tags for a month, then remove the snippet.
7. **Broken publish.** Publish the last good version first. Look for the cause in a workspace, not on the live site.
