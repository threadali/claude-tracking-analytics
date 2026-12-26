# Funnel checks

`references/steps.md` says what to look at on the page. These lines check the analysis itself, before, during and after the script. Record each id as `pass`, `fail`, `na` or `unchecked`, with the count, the segment and the dates. A fault here means the leak may not exist.

## Contents
Definition D1 to D9. Counting C1 to C10. Splitting S1 to S9. Comparing Q1 to Q8. The leak L1 to L8. The page as a visitor V1 to V8. Prize P1 to P6. After the change A1 to A6. By funnel. Reading GA4's funnel report. What a pattern across segments means. From leak to lead. Fix methods. Mistakes in the write up.

## Definition
- [ ] **D1. The last step is an outcome the business is paid for, or a lead it accepts.** Fault, "form opened". Fix, move the end to the result.
- [ ] **D2. The first step is one where people could go on.** Fault, all site visits, support pages included. Fix, start at the first page with the offer.
- [ ] **D3. Each step is something the visitor does or sees.** Fault, an internal event such as a script call. Fix, use the screen or the action.
- [ ] **D4. Steps are needed to finish.** Fault, an optional step, such as a coupon, sits in the chain. Fix, take it out and compare those who did and did not.
- [ ] **D5. There are few enough to read.** Ideally four to seven. Fault, fourteen rows. Fix, one funnel for the path, a second for the inside of one step.
- [ ] **D6. The time allowed fits the purchase.** Fault, one session for a purchase that takes two weeks. Fix, people and a longer window.
- [ ] **D7. All people in the period had that time.** Fault, those who arrived yesterday count as lost. Fix, end the entry dates one window ago.
- [ ] **D8. Every branch is known.** Wallet, guest, signed in, quote, phone. Fault, one branch reads as a leak. Fix, a funnel for each, or a step that all share.
- [ ] **D9. The definition is saved with a date.** Fault, the next analyst builds another. Fix, one line for each step with its event and condition.

## Counting
- [ ] **C1. Each step event was seen once on a phone and on a desktop.** Fault, doubled at one step. Fix, `tracking-debugging` before any reading.
- [ ] **C2. No step counts views where others count people.** Fault, 4,000 views against 900 people. Fix, one unit.
- [ ] **C3. The step is counted when reached, not when its page loads early.** Fault, a one page checkout that sends all steps at once. Fix, send on completion.
- [ ] **C4. Steps have different numbers.** Fault, two steps exactly equal, so they fire together. Fix, drop one or repair it.
- [ ] **C5. The last step agrees with the backend within the usual gap.** Fault, off by far more than other weeks. Fix, `data-reconciliation`.
- [ ] **C6. Consent is the same at each step.** Fault, people accept at step two and appear there from nowhere. Fix, a closed funnel from the first step they are seen.
- [ ] **C7. Sessions do not break inside.** Fault, a new session after a log in, a payment page or half an hour. Fix, people as the unit, and repair the break.
- [ ] **C8. Reloads and back steps count once.** Fault, 1.8 events for each person at one step. Fix, count people, then ask why they reload.
- [ ] **C9. Staff, tests and bots are out.** Fault, a monitoring tool walks through checkout each hour. Fix, exclude it by its own mark.
- [ ] **C10. Tracking did not change in the period.** Fault, a new event version on the tenth. Fix, use dates from one side only.

## Splitting
- [ ] **S1. Device first.** Phone, desktop, tablet. Fault, only the average is read. Fix, run the script on two.
- [ ] **S2. Browser and system inside the weak device.** Fault, "phones are bad" when one app browser is. Fix, compare browsers at the leaking step.
- [ ] **S3. Channel by intent.** Brand search, other search, paid social, email. Fault, a page is blamed for cold visitors. Fix, compare the page on warm traffic only.
- [ ] **S4. New and returning.** Fault, loyal buyers hide a broken first visit. Fix, judge pages on new visitors.
- [ ] **S5. Landing page.** Fault, one page brings half the losses. Fix, treat it as its own case.
- [ ] **S6. Country and language.** Fault, delivery or payment not offered there. Fix, take them out or serve them.
- [ ] **S7. Product, price band or plan.** Fault, one sold out line is the leak. Fix, stock, not design.
- [ ] **S8. Day and hour.** Fault, losses gather when support is closed or a job runs at night. Fix, look at that hour.
- [ ] **S9. Each split was planned.** Write the list before looking. Fault, thirty tried and one shown. Fix, say how many were tried.

## Comparing
- [ ] **Q1. Same dates.** Fault, phone for March, desktop for the quarter. Fix, one range.
- [ ] **Q2. Both groups are large enough at the weak step.** Fault, 18 people. Fix, a longer period or a wider group.
- [ ] **Q3. The gap passed the script's test.** Fault, a gap marked as possible noise is reported. Fix, call it a thing to watch.
- [ ] **Q4. It also held in a second period.** Fault, one month only. Fix, run the month before.
- [ ] **Q5. A real gap is also a large one.** Fault, 0.3 points on huge traffic treated as the leak. Fix, look at the people lost, not the p value.
- [ ] **Q6. The groups want the same thing.** Fault, trade against private buyers. Fix, compare like with like.
- [ ] **Q7. The mix did not do it.** Fault, a total rate fell, each segment held. Fix, say mix and stop looking at the page.
- [ ] **Q8. The step before did not change who arrives.** Fault, a stricter step two sends fewer, keener people to step three, which looks better. Fix, judge from the first step to the last.

## The leak
- [ ] **L1. It is stated as people, rate, segment and dates.** Fault, "checkout is weak". Fix, "1,050 of 2,100 phone carts did not reach checkout in May".
- [ ] **L2. It is old or new, and the chart shows which.** Fault, not looked at. Fix, the weekly rate for six months.
- [ ] **L3. A new leak has a release beside it.** Fault, design ideas offered for a broken button. Fix, the log first.
- [ ] **L4. Where they went is known.** Read the next page of those who left the path. Fault, "they left" though many went to the delivery page. Fix, answer that question on the step.
- [ ] **L5. Those who come back are counted.** Fault, called lost and bought next day. Fix, the share who finish within the window.
- [ ] **L6. Errors at the step are counted.** Fault, not tracked, so nobody can say. Fix, add an error event, wait two weeks.
- [ ] **L7. Speed at the step is read by device.** Fault, only the home page was tested. Fix, test that step on a phone connection.
- [ ] **L8. The leak is not good news.** Fault, a price shown early sends away people who would never buy. Fix, judge later steps and money.

## The page as a visitor
- [ ] **V1. Done by hand on a phone, on mobile data, signed out.** Fault, tested on office wifi in an admin account. Fix, a clean phone.
- [ ] **V2. Done with one thumb.** Fault, the button hides under a bar or a chat bubble. Fix, name both parts and take a picture.
- [ ] **V3. Done wrongly on purpose.** Empty field, wrong postcode, expired card in test mode. Fault, the message is vague or far from the field. Fix, note the exact words.
- [ ] **V4. Done with the back button.** Fault, the form is empty again. Fix, keep what was typed.
- [ ] **V5. Done in the browser inside a social app.** Fault, log in or payment fails there. Fix, a way out to the normal browser, or another method.
- [ ] **V6. Done in each language sold in.** Fault, an error in English on another language's page. Fix, translate it.
- [ ] **V7. Done as someone returning after a day.** Fault, the cart is gone. Fix, keep it.
- [ ] **V8. Every question a buyer has at this step has an answer in sight.** Write them down first. Cost, time, return, safety, who to ask. Fault, one takes a click away from the path. Fix, put the answer beside the button.

## Prize
- [ ] **P1. The better rate is real.** Another segment or an earlier month. Fault, an industry figure. Fix, the site's own.
- [ ] **P2. Later steps use the weak segment's own rates.** Fault, the strong one's, which doubles the gain. Fix, recount.
- [ ] **P3. Only people who can gain are counted.** Fault, out of stock or not delivered to. Fix, take them out.
- [ ] **P4. Two cases are shown.** Fault, one figure that becomes a promise. Fix, the upper bound and a quarter to a half of it.
- [ ] **P5. It is given for a stated period.** Fault, a month turned into a year in a season. Fix, name the month.
- [ ] **P6. Cost and effort are beside it.** Fault, a prize with no price. Fix, small, medium or large, by the person who would do it.

## After the change
- [ ] **A1. The change was tested, or its date is marked.** Fault, three changes in one week. Fix, one at a time where traffic allows.
- [ ] **A2. The whole funnel is judged.** Fault, more reach step three and the same number buy. Fix, the final count decides.
- [ ] **A3. Quality is judged.** Fault, more leads, fewer accepted. Fix, read the CRM.
- [ ] **A4. The same weeks and mix are compared.** Fault, before and after a sale. Fix, a test, or last year beside it.
- [ ] **A5. Tracking was checked after the release.** Fault, the new button has no event, so the rate "fell". Fix, C1 again.
- [ ] **A6. A change with no effect is written down.** Fault, tried again next year. Fix, one line in the log.

## By funnel

| Funnel | Run first | The usual surprise |
|---|---|---|
| Store checkout | D8, C3, S2 | Wallet buyers skip steps and look lost |
| Considered purchase | D6, D7, L5 | Most "lost" people return within the window |
| Lead form | C1, L6, A3 | An error nobody tracked, or sends that sales reject |
| Software sign up | C7, V5, D1 | The confirmation mail breaks the session |
| Application in many pages | D5, V4, V7 | People stop to fetch a document |
| Booking | S6, S8, L4 | No free dates shown, so the search was the leak |
| Content to newsletter | S4, D2 | Subscribers see the prompt again and count as losses |

## Reading GA4's funnel report
- Check whether the funnel is set to open or closed before reading any rate.
- Check whether each step must follow directly or may follow at any time.
- Read the time limit between steps, if one is set.
- Break down by one dimension at a time and note that the breakdown may show only the largest values.
- Look for a sampling or data limit notice at the top.
- Use the people behind a step, not events, unless the question is about events.
- Copy the settings into the notes. A picture of the chart does not hold them.

## What a pattern across segments means

| Pattern | Reading | Next |
|---|---|---|
| One segment weak at one step | Fault or a poor fit there | V1 to V6 on that segment |
| One segment weak at all steps | Weaker intent | Traffic and offer, not the page |
| All weak at one step | The step itself | L4, V8 |
| All fell on one date | Release or tracking | C1, C10 |
| Rate better, count lower | Fewer weak visitors | Check what was paused |
| Count higher, rate lower | More weak visitors | Judge profit, not rate |
| Strong early, weak at payment | Cost, trust, method, error | Payment provider's report |

## From leak to lead
Write each lead in four lines, so that it can be proven wrong.
1. **Seen.** The count, the segment and what was found on the page.
2. **Belief.** Why people stop, in plain words.
3. **Change.** One change that would remove it.
4. **Proof.** Which number moves, by how much at least, by when. And what result would end the idea.

Illustrative. Seen, 60 percent of phone checkouts stop at payment and the wallet button is below the fold. Belief, people do not want to type a card number on a phone. Change, the wallet button first. Proof, phone orders for each checkout up from 40 to at least 44 percent over four weeks. Ended if the button's use rises and orders do not.

## Fix methods, smallest first
1. **Repair.** A broken button, a missing method, an error. No test needed. Proof, done by hand, then the daily count.
2. **Say it sooner.** Cost, time and returns moved to the step before. Proof, fewer visits to the delivery page and more people through.
3. **Remove.** A field, a step, a forced account. Ask who uses the data first.
4. **Offer another way.** Guest, wallet, call back. Track it as its own branch.
5. **Send better visitors.** Exclude the segment that never buys, match the page to the ad.
6. **Change the offer.** Price, delivery line, trial. The owner's decision, and always a test.
7. **Needs approval.** All of 3 to 6, and any test that takes money or stores answers.

## Mistakes in the write up
- "Users dropped off" with no count.
- A cause in the headline that rests on counts alone.
- The prize without the word "at most".
- Six leaks of equal weight. Choose one, list two.
- A picture of a funnel with no definition under it.
- Hiding that the last step is short of the backend.
