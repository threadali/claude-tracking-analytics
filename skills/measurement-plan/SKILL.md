---
name: measurement-plan
description: Write a measurement plan and GA4 tracking plan that starts from the decisions the business has to make, then sets the KPIs, the events, the parameters, the key events and an owner for each row, and checks every name against GA4 naming rules and limits with a script. Use when asked what to track, for a tracking plan, measurement plan, KPI framework, event taxonomy, event naming convention, analytics requirements or a data layer spec for developers, which events should be key events, or how to measure a new site, app, campaign or feature before anything is installed.
metadata:
  version: 1.1.0
---

# Measurement plan

Tracking that starts from the tool collects everything and answers nothing. This skill starts from the decisions the business has to make and works down to a table a developer can build from and a marketer can read.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **Decisions first.** No event without a decision or a KPI beside it. A row with no purpose is cut, not kept for later.
- **Ask first**
  - Renaming an event that reports, audiences or ad accounts already use.
  - Changing the definition of a lead, order or revenue. It breaks every past comparison.
  - Tracking anything about health, money trouble, religion, children or similar.
- **Never**
  - Put a baseline or target in the plan that nobody supplied. Write "to be read from" and the report name.
  - Plan an email, phone, name, exact address or free text field as a parameter.
  - Copy a plan from another site without redoing the decisions.
- **Where facts come from.** The owner for decisions and definitions, the store or CRM for baselines, the live site for what is tracked now, Google's published rules for names and limits. When marketing and sales define a lead differently, show both and ask. Do not blend them.

## 0. Start
1. The business and how it earns. Leads, orders, bookings, subscriptions or ad views.
2. The decisions the numbers must support in the next quarter. Where to spend, what to fix, what to stop.
3. The places to measure. Site, app, a checkout or booking tool on another domain, the CRM.
4. What is installed today and who can change the site.

When line 2 is missing, ask "What decisions will this data inform?" as the first open question and still draft the plan on the most likely answer.

**The case decides the size.**

| Case | Do |
|---|---|
| New site, nothing installed | Full plan, launch phase of about five to ten events |
| Existing site with tracking | List what arrives first, mark each keep, rename, fix or stop, then add |
| One campaign or landing page | One outcome, its value, the tags on the links. Half a page |
| One new feature | The decision it must earn, one success event, one failure event |
| Redesign or platform move | Freeze names. Map each old event to its new trigger so history continues |

Starter plans for seven business types, each with its trap, are in `references/plans-by-business.md`. Start there, then cut.

## 1. Write the decisions
As many as are really being made, usually three to five. One is enough for a small job. Each in this form. "Every month we decide whether to X or Y, and we would choose X if the number is above Z."
- Test each one. If no answer would change what is done, drop it.
- Name who decides. A decision with no name is a curiosity.
- Reject "understand our users" and "see performance". Ask what they would do next.

## 2. One KPI for each decision
| Decision | KPI | Exact definition | Read from | Baseline |
|---|---|---|---|---|
| Which channel gets more budget | Cost for each qualified lead by channel | Spend divided by leads the sales team accepted | Ad platforms and CRM | Fill from last quarter |
| Is the site turning visits into leads | Lead rate | Sessions with `generate_lead` divided by sessions | GA4 | Fill from last 28 days |

A KPI needs a number, a period and a comparison. "More traffic" is a wish.

Checks for each KPI.
- [ ] It moves when the business does better, and only then.
- [ ] It can be read within the decision's rhythm. A yearly number cannot steer a weekly choice.
- [ ] Someone can change it.
- [ ] It has a partner that catches cheating. Lead count beside lead quality, clicks beside orders.
- [ ] Its definition has all seven parts from the reference file.
- [ ] Its baseline is read, or marked missing with who will supply it.

## 3. Map the journey
Write the steps from first visit to money, including steps off the site. For each, ask three things.
1. Would losing people here change what we do. Yes makes it an event.
2. Does GA4 collect it already. Page views, scrolls and outbound clicks need no row of their own beyond "automatic".
3. Who knows it happened. The browser, the server, a third party tool or a salesperson. That decides how it is tracked.

Then add the failure events worth having. A form error, an empty search, a declined payment. These explain a leak that success events only show.

## 4. Name events and parameters
- **Recommended names first.** `sign_up`, `login`, `generate_lead`, `search`, `share`, `select_content`, and for stores `view_item`, `add_to_cart`, `begin_checkout`, `purchase`, `refund`. Keep Google's exact spelling. This is the one exception to object then action.
- **Fire on success, not on a click.** `generate_lead` fires when the server accepts the form. A click on Send counts people who then saw an error.
- **One event, many values.** Send `generate_lead` with `form_name`, not one event for each form.
- **GA4 limits on a standard property.** Names up to 40 characters, starting with a letter, with letters, numbers and underscores only. 25 parameters on an event. Values up to 100 characters. 50 event scoped custom dimensions, 25 user scoped, 50 custom metrics and 30 key events. Names are case sensitive.
- **Never send personal data.** No email, phone, name or full address in any event, parameter or page address.

**One event or several**

| Question | Answer |
|---|---|
| Same action, different place or product | One event with a parameter |
| Different action with a different meaning | Two events |
| Two steps of one form | One event with a `step_name`, unless each step is a decision |
| Same action on site and app | One event, the platform is recorded already |

**Parameter checks**
- [ ] A named report will be split by it.
- [ ] Its values are a known list, ideally under about fifty. Use bands for numbers with many values, such as `1_to_10`, `11_to_50`.
- [ ] Type and one example are written.
- [ ] The value exists at the moment the event fires.
- [ ] It does not repeat what GA4 already knows, such as page address, device or country.
- [ ] No visitor can type into it.

## 5. Choose the key events
Mark an event only when all four are true.
1. It is money, or a step that the sales team or finance would recognise.
2. It fires on success.
3. More of it is always better.
4. Someone will be asked about its number.

Two to five for most sites. Give each its counting method, once in a session for leads, every time for orders.

## Tracking plan columns
| Column | What goes in it |
|---|---|
| event | The exact name sent |
| trigger | The moment it fires, in words a developer can test |
| parameters | Name, type and one example value for each |
| key_event | yes or no |
| purpose | The decision or KPI it feeds |
| owner | Who builds it and who checks it |
| phase | launch or next |

Add two more when more than one team is involved. `source` for who announces it, page, server or tool, and `consent` for what it needs.

## The checker
Save the plan as a CSV with the columns above and run this from the skill's folder. A sample plan is in `assets/sample-plan.csv`.

```
$ python scripts/lint_tracking_plan.py assets/sample-plan.csv
Level   Row  Event                        Finding
NOTE      2  page_view                    GA4 collects this one itself. Keep it in the plan as automatic and do not send your own.
ERROR     4  Phone Click                  Name must start with a letter and use only letters, numbers and underscores.
WARN      5  signup                       GA4 has a recommended event for this, sign_up. Use it so built in reports fill in.
ERROR     6  quote_calculator_completed_w Name is 51 characters. GA4 allows 40.
ERROR     6  quote_calculator_completed_w Parameter ga_step starts with a prefix GA4 reserves.

Events in the plan         6
Key events                 4 of 30 allowed
Custom parameters          5 need a custom dimension, 50 event scoped slots allowed
Errors and warnings        3 and 1
Verdict                    Fix the errors before anyone builds from this plan.
```

Use `python3` where `python` is not found. The fixed rows read `phone_click`, `sign_up` and `quote_calculator_completed` with the parameter `calculator_step`.

To check a few names before a plan exists, type them in.

```
python scripts/lint_tracking_plan.py --names "Quote Form Submit" signup phone_click
```

The checker cannot see meaning. Read every row yourself for the following.
- A trigger a tester could not follow. "User engages with form" is not a trigger.
- Two rows that describe the same moment.
- A purpose that names a tool or a report, not a decision.
- A key event the owner did not recognise when read aloud.

## 6. Split launch and next
| Put in launch | Put in next | Cut |
|---|---|---|
| Money events and what is needed to split them by channel | Steps that explain a leak | Anything "nice to have" |
| Anything lost for good if it starts late | Content and engagement detail | Clicks on every button |
| Events a developer can finish this sprint | Events that need another team | Events nobody would check in a month |

## Things plans usually forget
- Leads that arrive by phone, chat, email or a social inbox.
- Success messages inside a pop up or an embedded tool.
- What happens after the lead. Accepted, lost, won.
- Refunds and cancelled orders.
- The logged in state, so staff and customers can be told from prospects.
- Consent. Which rows exist only for people who agreed.
- The second language, the second brand, the app.
- The start date of each event, without which a chart shows a rise that is only a launch.

## Judge the plan
Hand it over when the checker shows no error and every line holds for the launch rows. A gap that touches only later rows is listed as open.

| Part | Holds when |
|---|---|
| Decisions | Each has a person and a choice |
| KPIs | One each, all seven definition parts, baseline read or owned |
| Triggers | Every one testable from its wording, on success |
| Names and parameters | Checker clean, closed lists, no overlap |
| Key events | Each passed the four tests |
| Ownership | Builder, checker, phase and version on every row |

Work through `references/checks.md` before judging it. It holds 77 checks with fault and fix, vague triggers rewritten, how to sort an old event list, a redesign map and a one hour workshop.

A plan with a personal data field fails until it is removed.

## Illustration, a coffee chain's app
A made up coffee chain has shops, an app and a rewards programme. The choices are examples.
- **Decision.** Push app ordering or in shop sign up for rewards next month.
- **KPI.** New members who order again within 30 days, by how they joined.
- **Events.** `sign_up` with `method` as `app` or `in_store_code`, `purchase` with `order_type`.
- **Cut.** `drink_customised`. Interesting, and no one in the room would act on it.
- **Partner number.** Orders for each member, so a flood of members who never return does not look like success.

## Confirm with the owner, only when it changes the work
- **What will you decide with this.** Draft on the most likely answer and mark it.
- **What counts as a lead, order or customer.** Recommend the definition sales or finance already uses.
- **Which events may be stopped.** Recommend stopping any not opened in a report for six months.

## Rules that matter
- Fewer events that people use beat a long list nobody reads. Ten well built events cover most lead sites.
- Decide the definition of a lead, an order and revenue once and write it at the top of the plan. With tax or without, with shipping or without, before refunds or after.
- A plan is not done until someone can test each trigger from its wording alone.
- Version the plan. Every change gets a date, a name and a reason.
- Do not design an A/B test here. Track the exposure with `experiment_id` and `variant` and leave the test design to a testing method.

## Output format
The KPI table, tracking plan and action list are tables. Everything else is short bullets.
1. **Brief** and the first open question.
2. **Decisions**, each with its person.
3. **KPI table** and definitions.
4. **Tracking plan**, launch rows then next. Existing sites add a column for keep, rename, fix or stop.
5. **Dimensions to register** and key events with counting method.
6. **Checker output** and what was fixed.
7. **Test line for each launch event.** Do this, expect that event with these values, and nothing when it fails.
8. **Actions.** Number, action, who, effort, what it unlocks.
9. **What does not hold, still open and version note.**

When a source is missing, print it. `skipped: CRM report, not supplied. Baseline for accepted leads left empty.`

## Done means
Every line of the judgement holds for the launch rows, the owner has read the decisions and definitions and said yes, the developer has read the triggers and has no question, and the plan has a version and a date.

## Related skills
Next, with the plan as a CSV.
- `ga4-setup` registers dimensions and key events. `gtm-setup` turns rows into a data layer contract.
- `ecommerce-tracking` for store rows. `conversion-tracking` for what goes to ad platforms.
- `ga4-audit` checks the property against the plan after a month. `marketing-dashboard` uses the KPI table.

## Limits
Say which numbers came from the owner and which are placeholders. The limits are those of standard GA4 properties as published by Google in December 2026, and paid properties allow more. The checker tests names and counts. It cannot tell whether an event is worth tracking.
