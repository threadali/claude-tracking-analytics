# Measurement plan checks

`scripts/lint_tracking_plan.py` checks names and counts. These lines check the thinking. Whether each row can be decided on, built, tested and still understood in a year. Record each id as `pass`, `fail`, `na` or `unchecked`, with the row or the words it refers to.

## Contents
Decisions D1 to D7. KPIs K1 to K10. Definitions F1 to F7. Triggers T1 to T10. Names and parameters N1 to N9. Values V1 to V6. Key events E1 to E6. Privacy P1 to P6. Coverage C1 to C8. Handover H1 to H8. By case. The workshop, one hour. Vague triggers rewritten. Sorting an old event list. A redesign map. Fix methods. Keeping the plan alive.

## Decisions
- [ ] **D1. Each one is a choice between two named things.** Fault, "improve marketing". Fix, "move budget from A to B, or not".
- [ ] **D2. Each has a person who makes it.** Fault, "the team". Fix, a name or a job title.
- [ ] **D3. Each has a rhythm.** Weekly, monthly, once. Fault, none, so nobody knows how fresh the number must be. Fix, ask when it was last made.
- [ ] **D4. The answer could go either way.** Fault, the choice is already made and the number is wanted as cover. Fix, drop it and say why.
- [ ] **D5. The level that changes the choice is written, or marked to be agreed.** Fault, no level, so every result supports what people wanted. Fix, ask "what number would make you stop".
- [ ] **D6. They are few enough to act on.** Usually three to five. Fault, eleven. Fix, order by money at stake, keep the top.
- [ ] **D7. The past was read.** What was decided last quarter, and on what. Fault, not asked. Fix, it shows which numbers are used in truth.

## KPIs
- [ ] **K1. One leads for each decision.** Fault, four of equal weight. Fix, one leads, the rest explain.
- [ ] **K2. It is a result, not an activity.** Fault, posts published, pages viewed. Fix, the step nearest to money that can be read in time.
- [ ] **K3. Its formula has a top and a bottom that are both defined.** Fault, "conversion rate" with no word on sessions or people. Fix, write both.
- [ ] **K4. Both parts come from systems that can be joined.** Fault, spend by campaign and leads by city. Fix, choose a shared split first.
- [ ] **K5. Enough happens to read it.** Fault, nine sales a month split by six channels. Fix, a longer period, an earlier step, or no split.
- [ ] **K6. Its natural movement is known.** Fault, a target inside weekly noise. Fix, the range of the last eight weeks beside it.
- [ ] **K7. A partner guards it.** Fault, cost for each lead with no quality. Fix, share accepted by sales.
- [ ] **K8. The person judged by it can move it.** Fault, a content team held to revenue alone. Fix, an earlier number they own, with revenue shown.
- [ ] **K9. The baseline is read from a named report.** Fault, a figure from memory. Fix, the report, the filter and the date, or "missing".
- [ ] **K10. Targets come from the owner.** Fault, "industry average". Fix, leave empty until someone sets one.

## Definitions
- [ ] **F1. All seven parts are filled.** Fault, "left out" is empty. Fix, ask about spam, staff, tests and existing customers.
- [ ] **F2. Sales and marketing read it aloud and agree.** Fault, each explains it in another way. Fix, both on one call, one sentence.
- [ ] **F3. Revenue says tax, shipping, discount and refunds.** Fault, one word. Fix, finance's own rule.
- [ ] **F4. A customer is defined.** First order ever, or first in a year. Fault, new customer share means two things. Fix, the store's flag, explained.
- [ ] **F5. The date rule is written.** Lead date or win date. Fault, last month's rate keeps rising. Fix, choose, then state how long until it settles.
- [ ] **F6. The system of record is named.** Fault, "GA4 or the CRM". Fix, one.
- [ ] **F7. A change has a date and keeps the old version.** Fault, overwritten. Fix, a new line with "from".

## Triggers
- [ ] **T1. A stranger could test it from the words.** Fault, "user submits form successfully". Fix, "the page shows Thank you after the server accepts the quote form".
- [ ] **T2. It says when it must not fire.** Fault, missing. Fix, error, double click, reload.
- [ ] **T3. It names every place.** Fault, "contact form" when there are three. Fix, list them or say "each form with this mark".
- [ ] **T4. Who knows is named.** Page, server, tool, person. Fault, the page is asked to report a payment that is confirmed later. Fix, the server.
- [ ] **T5. It happens in one moment.** Fault, "engages with the calculator". Fix, "result shown for the first time in the visit".
- [ ] **T6. How often it may fire is written.** Each time, once a page, once a visit, once ever. Fault, left to the builder.
- [ ] **T7. It does not lean on design.** Fault, "clicks the green button". Fix, the action's meaning.
- [ ] **T8. No two rows share a moment.** Fault, `sign_up` and `account_created`. Fix, one.
- [ ] **T9. Failure has its row where it explains a leak.** Fault, only successes. Fix, an error event with a type from a list.
- [ ] **T10. Automatic events are marked as automatic.** Fault, a developer builds a second scroll event. Fix, a column, and no build line.

## Names and parameters
- [ ] **N1. A standard name is used where one fits.** Fault, `form_submitted` for a lead. Fix, `generate_lead`.
- [ ] **N2. One pattern for the rest.** Object, then action, one form of the verb. Fault, `clickPhone`, `viewed_pricing`, `download`. Fix, the form most live events already use, the same throughout.
- [ ] **N3. The name does not hold a value.** Fault, `lead_london`, `lead_leeds`. Fix, one event and `location_name`.
- [ ] **N4. The name will be true after a redesign.** Fault, `homepage_banner2_click`. Fix, `promotion_selected` with a place.
- [ ] **N5. One idea has one parameter name.** Fault, `form`, `formName`, `form_id` for the same. Fix, one, used on every event.
- [ ] **N6. Each parameter names the report that uses it.** Fault, "might be useful". Fix, cut.
- [ ] **N7. The count of dimensions leaves room.** Fault, all slots planned in year one. Fix, stay under about half.
- [ ] **N8. Numbers to be added up are planned as metrics.** Fault, a price registered as a text label. Fix, type in the plan, metric in the property.
- [ ] **N9. Old names are listed beside new ones.** Fault, history breaks with no trace. Fix, a map with the date.

## Values
- [ ] **V1. Allowed values are listed.** Fault, "service name". Fix, the list, in the spelling to be sent.
- [ ] **V2. There is a value for "other" and one for "unknown", and they differ.** Fault, blanks. Fix, `other` when none fits, `unknown` when it could not be read.
- [ ] **V3. Values are the same in each language.** Fault, translated labels split one service in three. Fix, a code.
- [ ] **V4. Long lists are banded.** Fault, exact prices, exact counts. Fix, bands with fixed edges.
- [ ] **V5. Units are written.** Fault, `duration` of 90. Fix, `duration_seconds`.
- [ ] **V6. Money has its currency and its source field.** Fault, `value` alone. Fix, `currency`, and the order field's name.

## Key events
- [ ] **E1. The owner nods when it is read aloud.** Fault, "what is that". Fix, not a key event.
- [ ] **E2. It is not a step toward another key event.** Fault, `form_started` and `generate_lead` both marked, then added up. Fix, the last only.
- [ ] **E3. Its counting method is written.** Fault, left at the default. Fix, once for leads, every for orders.
- [ ] **E4. Its value is written, or its absence is.** Fault, leads worth very different sums count alike. Fix, relative values.
- [ ] **E5. Those sent to ad platforms are marked.** Fault, all are imported. Fix, one for each outcome, see `conversion-tracking`.
- [ ] **E6. None is an insight event.** Fault, `scroll_90` marked. Fix, keep the event, take off the mark.

## Privacy
- [ ] **P1. No row can carry contact details.** Read each example value as if it were real. Fault, `search_term` on a page where people type emails. Fix, filter at the source or cut.
- [ ] **P2. Page addresses and titles were checked too.** Fault, a name in the account page's title. Fix, the site changes it.
- [ ] **P3. Sensitive topics are neutral.** Fault, `condition=anxiety`. Fix, `service_type=consultation`, after the privacy owner's word.
- [ ] **P4. Consent is a column.** Fault, assumed. Fix, analytics, ads, or none needed by the owner's decision.
- [ ] **P5. The effect of consent on each KPI is stated.** Fault, a target that ignores people who declined. Fix, read the record for totals.
- [ ] **P6. Rows about staff are left out.** Fault, a sales person's name as a value. Fix, use the CRM.

## Coverage
- [ ] **C1. Every way to pay or ask is a row.** Form, phone, chat, message, email, booking tool, walk in. Fault, forms only. Fix, a row, even if it says "counted in the phone system".
- [ ] **C2. Every place is listed.** Site, shop, app, help centre, landing pages, second language. Fault, the booking domain is missing. Fix, one line for each with who can change it.
- [ ] **C3. The step after the lead is in the plan.** Fault, it ends at the form. Fix, accepted, won and lost, read from the CRM.
- [ ] **C4. The key that joins them is in the plan.** Fault, no lead id. Fix, a parameter with the record's id.
- [ ] **C5. Refunds, cancellations and no shows are decided.** Fault, not mentioned. Fix, one line on where they are read.
- [ ] **C6. Every KPI can be computed from the rows.** Take each and write its formula with event names. Fault, a part is missing. Fix, add it or drop the KPI.
- [ ] **C7. Every row feeds a KPI or explains one.** Fault, orphans. Fix, cut.
- [ ] **C8. Traffic sources are covered.** Fault, a channel question with no link convention. Fix, `utm-tracking`.

## Handover
- [ ] **H1. Builder and checker are two people.** Fault, one. Fix, a second pair of eyes for money events at least.
- [ ] **H2. The developer has said what is hard.** Fault, the plan came back in week three. Fix, read it together before the owner signs.
- [ ] **H3. Launch rows fit the time there is.** Fault, twenty for one sprint. Fix, money first.
- [ ] **H4. Each launch row has a test line.** Fault, "test everything". Fix, do this, expect that, and nothing on failure.
- [ ] **H5. Dates are planned.** Built, tested, live, first read. Fault, the first report is due before the data exists. Fix, move the report.
- [ ] **H6. The plan has one home.** Fault, three copies. Fix, one address, others link to it.
- [ ] **H7. Version, date and reason are on top.** Fault, `plan_final_v3`. Fix, a change list in the file.
- [ ] **H8. The first review is booked.** Fault, open ended. Fix, four weeks after launch.

## By case

| Case | Run first | The usual trap |
|---|---|---|
| New site | D1, C1, H3 | Copying a list from a blog post |
| Existing tracking | N9, T8, E2 | Renaming events that ads bid on |
| One campaign | K5, C8, C3 | A plan larger than the campaign |
| New feature | D5, T5, K6 | Success defined after launch |
| Redesign or platform move | T7, N9, H5 | Tracking starts a week after the new site |
| Two brands or countries | V3, F2, C2 | Same event, different meaning |
| Sensitive services | P1, P2, P3 | The page address tells the story |

## The workshop, one hour
Use it when several people must agree. Send the brief and the list of current reports the day before.
1. **Ten minutes.** Each person writes the last two choices they made with a number, and one they made without.
2. **Ten minutes.** Group them. Keep those that come back and cost money.
3. **Fifteen minutes.** Turn each into "X or Y, and the level that changes it".
4. **Fifteen minutes.** Define lead, customer and revenue aloud. Write what is left out.
5. **Ten minutes.** Name who owns each line and what will be stopped.

Do not open the analytics tool in the room. People then ask for what it shows, not for what they need.

## Vague triggers rewritten

| Written | Rewritten |
|---|---|
| User submits form | The server returns success for the quote form. Not on a validation error, not on reload |
| Call made | The call system logs an answered call of an agreed length on the site's number |
| Video watched | The visitor has pressed play and half of the video has played, once for each page |
| Pricing viewed | The price table is half visible for two seconds, once for each page |
| Account created | The account record exists on the server, sent with `method` |
| Trial active | The first project is saved, once for each account |
| Checkout error | The payment provider refuses. `error_type` from a list of six |

The seconds, shares and list sizes are examples. Set your own and keep them.

## Sorting an old event list
Export event names with counts for 90 days. Then give each one word.
- **Keep.** In the plan, right trigger, right name.
- **Rename.** Right moment, wrong name. Run both for a month, then stop the old one.
- **Fix.** Right name, wrong moment. Date the change, since the count will move.
- **Merge.** Several names, one action. One event with a parameter.
- **Stop.** No report, audience, ad account or person uses it. Ask in writing first.
- **Unknown.** Nobody claims it. Find the sender before you judge it.

## A redesign map
One row for each current event, before design is final.

| Now | Fires on | New trigger | Name | Who | Tested on staging |
|---|---|---|---|---|---|
| `generate_lead` | Thank you page | Push on server success | Same | Developer | Date |
| `pricing_viewed` | Old page address | Price section shown | Same | Container | Date |
| `brochure_download` | File link | Removed with the page | Ends | Owner said yes | Date |

Keep names where the meaning is the same. Keep the old site's last full month exported. Compare the first two weeks by event, not by total.

## Fix methods, smallest first
1. **Cut.** Remove orphans and "nice to have". Always the quickest gain.
2. **Reword triggers.** One hour with the developer.
3. **Merge names.** Parameter in place of twins.
4. **Fill definitions.** One call with sales or finance.
5. **Read baselines.** From named reports, with the date.
6. **Move rows to next.** Until launch fits the sprint.
7. **Needs approval.** A new meaning for lead, customer or revenue. Any rename that ads or audiences use. Any sensitive row.

## Keeping the plan alive
- **Every release.** The developer reads the plan's rows for the pages touched.
- **Every month.** New event names that are not in the plan are listed and given an owner.
- **Every quarter.** Each decision is read again. Still being made. Still by that person. Drop those that are not.
- **Every year.** Events that no report opened are proposed for stopping, with a yes needed.
