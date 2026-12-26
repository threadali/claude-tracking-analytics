---
name: gtm-setup
description: Build or tidy a Google Tag Manager container with a data layer contract for developers, a naming convention, variables, triggers that fire on real success, GA4 event tags, consent checks, a preview test and a versioned publish. Use when asked to set up Google Tag Manager or GTM, add a tag, create a trigger or variable, write a dataLayer push, track a form submit, button click or thank you page through GTM, organise a messy container, track a single page app, or explain how the data layer, triggers and tags fit together.
metadata:
  version: 1.1.0
---

# GTM setup

A container is a small program that runs on every page of the site. Treat it like one. This skill builds it from a written contract with the developers, names things so the next person can read them, and tests before publishing.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **A build sheet, not a silent publish.** Publishing needs a yes for each version, with what changes written out.
- **Ask first**
  - Publishing, rolling back, or merging someone else's workspace.
  - Adding any custom HTML or a community template that is new to the container.
  - Pausing a tag an ad account bids on.
  - Changing site code or a plugin.
- **Never**
  - Delete. Pause, note the reason and date, remove after a month with approval.
  - Paste a vendor's script without reading what it loads.
  - Put a password, API secret or access token in a container. Anyone can read a published container from the browser.
  - Send personal data. The data layer is readable by every tag on the page.
  - Scrape a price, name or status from visible text when the developer can push it.
- **Where facts come from.** The container export, the live page source, preview, the tracking plan, then what people say. If the plan and the container disagree on a name, ask which one reports already depend on.

## 0. Start
1. The site, its platform and whether pages reload or the site is a single page app.
2. The events to build, from the tracking plan. With no plan, write one with `measurement-plan` first.
3. Who can change the site's code, and how fast.
4. What is in the container today and what else loads tags. Plugins, theme settings, pasted code.

**The site decides the build.**

| Site | What changes |
|---|---|
| Server rendered pages, developer available | Pushes on success for everything. The best case |
| Site builder with no code access | Built in triggers and thank you pages. Write down which counts are attempts |
| WordPress or a similar plugin site | The form plugin may already push. Look in the console before building. Turn off its own GA4 option if the container sends the same event |
| Hosted store checkout | The container may not run on checkout pages. Use the platform's own event route, see `ecommerce-tracking` |
| Single page app | Route changes, stale values and doubled listeners. Use the recipe |
| Several sites, one container | Hostname guard and lookup tables. Split when teams or release dates differ |

**New container or old one.** New, go to step 2. Old, do step 1 first and build nothing until it is done.

## 1. Read an existing container
Export it under Admin, Export Container, and run the linter from the skill's folder.

```
$ python scripts/lint_container.py assets/sample-container.json
Container GTM-SAMPLE1, 6 tags, 2 triggers, 3 variables

Level  Item                             Finding
ERROR  GA4 - Event - generate_lead      generate_lead fires on a click. It counts attempts, not successes.
ERROR  Lead event copy                  generate_lead fires on a click. It counts attempts, not successes.
ERROR  generate_lead                    Sent by 2 tags on the trigger Click - send button, GA4 - Event - generate_lead, Lead event copy.
ERROR  {{CONST - GA4 ID}}               Loaded by several Google tags, GA4 - Config, google tag new.
WARN   Chat widget                      Custom HTML. Confirm who wrote it and what it loads.
WARN   Chat widget                      No consent setting. Tags of other vendors do not read Google's signals by themselves.
WARN   DOM - price text                 Reads the visible page. It breaks when the design changes. Ask for a data layer value.
NOTE   CE - generate_lead               Trigger used by no tag.
NOTE   Chat widget                      Name does not follow Platform - Type - Detail.
NOTE   DOM - price text                 Variable used nowhere.
NOTE   Lead event copy                  Name does not follow Platform - Type - Detail.
NOTE   Meta - Lead                      Paused. Keep it only with a reason in its notes.
NOTE   google tag new                   Name does not follow Platform - Type - Detail.

Errors 4, warnings 3, notes 6
```

An error is a likely wrong number. A warning needs a person to look. A note is tidiness. Use `python3` where `python` is not found.

Then read what a script cannot judge.
- **Each custom HTML tag.** What it loads, from where, who asked for it, whether it is still paid for.
- **Each trigger with a condition on text or a class name.** These break at the next redesign.
- **Users.** Who can publish. Ideally two or three people.
- **Unpublished workspaces.** Old edits that would go live with your version.
- **Version history.** Named or blank, and the date of the last ten.
- **What the container cannot show.** Load the live page and list tags that come from plugins, the theme and apps.

Then work through `references/container-checks.md`, 62 lines on install, data layer, triggers, tags, variables, consent and control, each with its fault and fix. The same file has a plan for cleaning up an old container in stages.

Decide for each tag. Keep, fix, pause or ask. Write the reason beside it.

## 2. Install once
- The snippet sits as high in the head as possible, the fallback right after the opening body tag.
- Consent default and the page's first push come above the snippet.
- One container ID on the live site. A second one needs an owner and a reason.
- No separate Google tag for the same property in the theme or a plugin.
- Exclude the container from script delay, combine and defer settings.
- Check every template, including landing page tools, checkout, account and 404.

## 3. Agree the data layer contract
Write one row for each push and get the developer's yes before building.

| Column | Rule |
|---|---|
| Event | From the plan. Lowercase with underscores, spelt once |
| When | The exact moment. "The server returns success", not "on submit" |
| Keys | Name, type, one example, allowed values |
| Missing | Leave the key out. Never send `""`, `"undefined"` or `0` for unknown |
| Page | Where it can happen |
| Test | Do this, expect that |

Checks on the contract.
- Same key, same meaning everywhere. `price` is not a unit price in one push and a total in another.
- Numbers as numbers, currency as a separate three letter code.
- Values are lists a person could write down. No free text from visitors.
- Values pushed with the event they belong to, so a slow page cannot leave an old value behind.
- On a single page app, reset keys that no longer apply. The data layer remembers them until the page reloads.

## 4. Pick each trigger
Use the highest rung the site allows. Lower rungs count attempts, not successes.

| Rung | Signal | Weakness |
|---|---|---|
| 1 | A data layer event pushed when the server confirms success | Needs a developer once |
| 2 | A thank you page view with its own address | Reloads and bookmarks count again |
| 3 | The built in form submission trigger | Misses forms sent by script. Fires on failed attempts too unless Check Validation is on |
| 4 | A click on the button | Counts every click, including ones that ended in an error |

Then narrow it.
- A click trigger matches on a stable id or a `data-` attribute added for tracking, not on button text.
- Page conditions use equals or starts with. Contains matches more than you think.
- A trigger used for money events is attached to one platform's tag at a time while testing.
- Two triggers on one tag mean either, not both. Use a trigger group for both.

## 5. Build the parts
- **Constants** for every ID, never typed into a tag.
- **A shared settings variable** for parameters every event carries.
- **One Google tag** for each destination, on Initialization.
- **One GA4 event tag** for each event name, with parameters mapped from data layer variables.
- **Ad platform tags** on the same trigger as the GA4 event, so counts can be compared.
- **Folders** by platform, and a note in each tag with who asked and when.
- **Consent.** Google's own tags adjust to the signals. Every other tag gets an additional consent requirement.

## Naming convention
| Item | Pattern | Example |
|---|---|---|
| Tag | `Platform - Type - Detail` | `GA4 - Event - generate_lead` |
| Trigger | `Type - Detail` | `CE - generate_lead`, `PV - thank you page` |
| Variable | `Type - Name` | `DLV - form_name`, `CONST - GA4 ID` |
| Folder | By platform | `GA4`, `Google Ads`, `Meta`, `Utilities` |
| Version | Date and change | `2026-12 lead events added` |

## Worked example, one lead event end to end
The developer adds this when the server accepts the quote form.

```js
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: "generate_lead",
  form_name: "quote_request",
  service_type: "bookkeeping",
  lead_value: 150,
  currency: "USD"
});
```

The container gets these parts.

| Part | Name | Settings |
|---|---|---|
| Variable | `CONST - GA4 ID` | Constant holding the measurement ID |
| Variable | `DLV - form_name` | Data Layer Variable, key `form_name`, version 2 |
| Variable | `DLV - service_type` | Data Layer Variable, key `service_type`, version 2 |
| Variable | `DLV - lead_value` | Data Layer Variable, key `lead_value`, version 2 |
| Variable | `DLV - currency` | Data Layer Variable, key `currency`, version 2 |
| Trigger | `CE - generate_lead` | Custom Event, event name `generate_lead`, exact match |
| Tag | `GA4 - Config` | Google tag, ID from the constant, fires on Initialization for all pages |
| Tag | `GA4 - Event - generate_lead` | GA4 Event, event name `generate_lead`, parameters `form_name`, `service_type`, `value` from `DLV - lead_value`, `currency`, fires on `CE - generate_lead`, requires analytics consent |

What the test must show. In preview, one `generate_lead` event appears in the left column after a real form send, the event tag fired once, and all four variables hold values. In GA4 DebugView the event arrives with the same four values. Sending the form with a missing field fires nothing.

## 6. Recipes
Ready parts and tests for forms, embedded forms, phone links, search, video, single page apps, second domains and a staging guard are in `references/recipes.md`. Use the matching one before inventing a trigger.

## Single page apps
The page does not reload, so the page view must be sent on each route change. Pick one way. Either GA4's own setting that listens for browser history changes, or a `page_view` pushed by the app on each route. Using both counts every page twice.

## 7. Test before publishing
Run the full list for every event. A tick needs something seen, not assumed. Which preview screen settles which question is in `references/container-checks.md`.
- [ ] The success case fires the tag once.
- [ ] The failure case fires nothing. Missing field, declined card, wrong format.
- [ ] A fast triple click fires once.
- [ ] Reload and back fire nothing new.
- [ ] Every variable has the right value and type at that event.
- [ ] After reject, tags that need consent stay silent. After accept they fire with no reload.
- [ ] Phone width and a second browser give the same result.
- [ ] The request leaves with the right event, property and values.
- [ ] DebugView shows it with all parameters.
- [ ] Page views still count one for each page.
- [ ] No new error in the console and no visible change to the page.

## 8. Publish and watch
- One subject in each version. Name it by date and change, and write why and who asked.
- Publish early in a working day, never before a weekend or in a sale.
- Compare the event's count with the backend after one day and after seven.
- Rollback rule. Page views move more than about 10 percent against the same weekday, or a money event stops. Publish the previous version first, look for the cause second.

## Where containers go wrong without anyone noticing
- A second container added by an old agency, still live.
- A tag firing on All Pages that was meant for one campaign.
- A lookup table with no default value, so new pages send nothing.
- A regex with an unescaped dot, matching other domains.
- A trigger on a thank you path that a new language version translated.
- A tag set to fire once per page on a single page app, where the page never reloads, so the second lead is lost.
- A chat or review widget that pushes its own events under names the plan already uses.
- A workspace edited months ago and published along with today's fix.

## Score the container
Judge it out of 100 before handing over. The pass line is 80 with no error left in the linter.

| Points | Category | Full marks when |
|---|---|---|
| 25 | One clean install | One container, one Google tag for each property, every template covered |
| 25 | Triggers on success | Every money event on rung 1, or rung 2 with repeat protection |
| 15 | Values | Right types, nothing scraped, nothing empty in the test |
| 15 | Consent | Every tag has the right requirement and passed accept and reject |
| 10 | Order | Names, folders and notes follow the convention, no orphans |
| 10 | Control | Few publishers, named versions, no stray workspace |

Half marks when most but not all of the line is true. An untested line scores nothing.

## Illustration, a contract for a streaming sign up
Take a made up film streaming service, where the money step is a subscription.
- `sign_up` when the account exists. Keys `method` with the allowed values `email`, `google`, `apple`.
- `plan_selected` when a plan is saved, with `plan_name`. Not on hover or card click.
- `purchase` when the first payment is confirmed by the server, with `transaction_id`, `value`, `currency`.
- Not tracked in the marketing container. What people watch. It answers no marketing decision and it is sensitive.

## Confirm with the owner, only when it changes the work
- **Can a developer add pushes.** Assume yes and mark the fallback rung for each event.
- **Who may publish.** Recommend two named people.
- **Is each unknown tag still needed.** Recommend pausing for a month.
- **Which property is live.** Assume the ID in the current site source, and show it.

## Output format
Tables for the build parts, short bullets for everything else.
1. **Brief** in four lines, with whether the container was seen or described.
2. **Linter result and decisions** for an existing container. Item, check id, finding, keep, fix, pause or ask, reason.
3. **Data layer contract**, each push as code with its table row.
4. **Variables, triggers, tags**, three tables.
5. **Consent need** for each tag.
6. **Test list** with results, or not run.
7. **Actions.** Number, action, who, effort, expected effect.
8. **Version name and note.**
9. **To remove from the site** and **still open**.

When a source is missing, print it. `skipped: container export, not supplied. Review rests on the live page only.`

## Done means
The linter shows no error, every test line is ticked or marked not run, the version is named, the contract is stored where developers can find it, and the first seven days have been compared with the backend.

## Related skills
- Before. `measurement-plan` gives the event list, `ga4-setup` the property.
- Beside. `consent-mode`, `ecommerce-tracking`, `conversion-tracking`.
- After. `tracking-debugging` for a tag that misfires, with the test list. `ga4-audit` a month later. `server-side-tracking` only once this container is clean.

## Limits
This skill returns a build sheet. It does not publish a container. The linter was tested on a made up export, so compare its first run with the container by eye. It reads one export and knows nothing of tags outside it, and its consent check covers only what the export records. Names of menus and tag types are those of Google Tag Manager in December 2026.
