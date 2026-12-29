---
name: funnel-analysis
description: Analyse a conversion funnel from step counts, find the step that loses the most people by count and by rate, compare two segments such as phone and desktop with a significance check, and size what fixing the leak could be worth, with a script that does the sums. Use when asked for funnel analysis, where users drop off, checkout or signup funnel drop off, how to read a GA4 funnel exploration, which step to fix first, why one device or channel converts worse, or to work out step conversion rates from a list of counts. Use it whenever funnel counts are shared, even when the sums look easy to do by hand, because it runs the funnel script and its significance check.
metadata:
  version: 1.1.0
---

# Funnel analysis

A funnel shows where people stop. Read by eye it misleads, because the step with the worst rate is often not the step losing the most people. This skill works the numbers out, compares segments fairly and says which leak to look at first.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **Find and size, do not redesign.** This skill names the leak and what to check. A change goes through a test or an owner's yes.
- **Ask first**
  - Sending a test order, form or sign up.
  - Watching session recordings, which may show personal data.
  - Adding events or changing step definitions in a report others use.
- **Never**
  - Fill in a missing step count.
  - Quote an average conversion rate for "the industry" as a target. Compare with the site's own segments and past.
  - Call a cause proven from counts. Counts say where, not why.
  - Present the prize as a forecast.
- **Where facts come from.** Step counts from one source and one definition, the backend for the last step, the payment provider for declines, the page itself for what is there. If GA4's last step and the backend differ, use the backend for the total and GA4 for the shape, and say so.

## 0. Start
1. The funnel. Its steps in order and the final action that counts.
2. The counts for each step, what they count and for which dates.
3. The segments worth comparing. Device, channel, new against returning.
4. Whether the step events are known to be tracked correctly.

**The funnel decides the unit and the window.**

| Funnel | Unit | Window | Steps, ideally four to seven |
|---|---|---|---|
| Store checkout | Sessions | Same visit | Product, cart, checkout, payment, purchase |
| Considered purchase | People | 7 to 30 days | First product view to purchase |
| Lead form | Sessions | Same visit | Offer page, form start, send, then accepted from the CRM |
| Software sign up | People | 7 to 14 days | Pricing, sign up, first useful action, paid |
| Content to newsletter | Sessions | Same visit | Article, prompt seen, sent |
| Application or quote in many steps | People | 30 days | One row for each page of the form |

**What was given decides the depth.** One list of counts gives rates and the biggest loss. Two segments add the comparison. Counts by device, channel and week allow the full method.

## The method
1. **Fix the definition.** Unit, dates, closed or open, order required, time allowed.
2. **Check the counts.** Work through the plausibility list below. Stop if one fails.
3. **Run the script** on the whole funnel.
4. **Split the leak**, one split at a time. Device, then channel, new against returning, country, landing page, browser.
5. **Compare fairly.** Same dates, same definition, both funnels through the script.
6. **Rule out tracking** at the leaking step.
7. **Compare with the past.** Is this step worse than last month, or has it always been so. New means a fault, old means design or fit.
8. **Pick the step to work on** with the choice table.
9. **Size the prize.**
10. **Look at the step itself** with `references/steps.md`, and collect two kinds of evidence.
11. **Write leads to test**, each with what would show it wrong.

**Plausibility list**
- [ ] No step is larger than the one before in a closed funnel.
- [ ] The last step is close to the backend, by the usual gap.
- [ ] No step rate is above about 95 or under about 1 percent without a reason.
- [ ] Each step holds enough. Under about 100 people a rate is a rough hint.
- [ ] Every way into the step sends the event.
- [ ] The dates hold no outage, sale or release that splits them.
- [ ] Both segments were able to do every step.

## Closed or open
| Type | Counts | Use when |
|---|---|---|
| Closed | Only people who entered at the first step and went through in order | You want step rates that mean something |
| Open | Anyone who did each step, wherever they entered | You want raw volume at each step |

Step rates from an open funnel can exceed 100 percent. Use a closed funnel for drop off questions.

## The script
Run it from the skill's folder.

```
$ python scripts/funnel.py --steps "Product page=12400" "Add to cart=1860" "Checkout=930" "Purchase=412"
Funnel
  Step                          Count  From previous  From first  Lost here
  Product page                 12,400
  Add to cart                   1,860          15.0%       15.0%     10,540
  Checkout                        930          50.0%        7.5%        930
  Purchase                        412          44.3%        3.3%        518
  Overall                  3.3% of Product page reach Purchase
  Biggest loss by count    Product page to Add to cart, 10,540 lost
  Biggest loss by rate     Product page to Add to cart, 85.0% lost
```

Two segments side by side.

```
$ python scripts/funnel.py --label Desktop --steps "Cart=900" "Checkout=540" "Purchase=324" --compare-label Phone --compare "Cart=2100" "Checkout=1050" "Purchase=420"
Desktop
  Step                          Count  From previous  From first  Lost here
  Cart                            900
  Checkout                        540          60.0%       60.0%        360
  Purchase                        324          60.0%       36.0%        216
  Overall                  36.0% of Cart reach Purchase
  Biggest loss by count    Cart to Checkout, 360 lost
  Biggest loss by rate     Cart to Checkout, 40.0% lost

Phone
  Step                          Count  From previous  From first  Lost here
  Cart                          2,100
  Checkout                      1,050          50.0%       50.0%      1,050
  Purchase                        420          40.0%       20.0%        630
  Overall                  20.0% of Cart reach Purchase
  Biggest loss by count    Cart to Checkout, 1,050 lost
  Biggest loss by rate     Checkout to Purchase, 60.0% lost

Step rate, Desktop against Phone
  Step                                  Desktop      Phone       Gap  Reading
  Cart to Checkout                        60.0%      50.0%    -10.0p  Real gap, p under 0.0001
  Checkout to Purchase                    60.0%      40.0%    -20.0p  Real gap, p under 0.0001
  Gap is in percentage points. A real gap passed a two sided test at 95 percent confidence.
```

Use `python3` where `python` is not found.

How to read the second run. Phone loses more at both steps and both gaps are real. The larger gap is at payment. If phone buyers completed checkout at the desktop rate, 1,050 checkouts would give 630 orders in place of 420. That is 210 more orders in the period as an upper bound, and it says the phone payment step is the first place to look.

## Which leak to work on
The biggest loss by count is usually near the top and the worst rate usually near the end. Neither wins by itself.

| Situation | Work on |
|---|---|
| One segment is well below another at a step, and the gap is real | That step for that segment. The better segment proves it can be done |
| A step got worse on a date | That step first. It is probably broken |
| Loss is close to the money and people have shown intent | That step. A small gain is worth more |
| Large loss at the top, traffic poorly matched | The traffic, not the page |
| All steps weak, all segments alike | The offer or the price. No page fix will do |
| Best step for years, no segment gap | Leave it |

Weigh the real candidates on prize, evidence and ease, in words. Pick one and say why it beats the next best. If only one leak is real, say so.

## Size the prize
1. Take people at the start of the weak step.
2. Multiply by the better rate, from a real segment or the site's own best month. Never from an article.
3. Carry through the later steps at the weak segment's own rates, not the strong one's.
4. Subtract what happens today. That is the upper bound.
5. Give a careful case at a quarter to a half of it.
6. Multiply by average value and margin if known.

An illustrative sum. 2,100 phone carts, 50 percent reach checkout against 60 on desktop. 210 more checkouts at the phone's own 40 percent is 84 more orders at most. A careful case is 20 to 40.

## Reading a step
| What you see | Look at |
|---|---|
| Large loss at the first step | Whether the traffic matches the page. Many visitors were never buyers |
| Loss at add to cart | Price, delivery cost and stock shown on the product page |
| Loss between cart and checkout | Surprise costs, forced account creation |
| Loss at payment | Payment methods offered, errors, the redirect to a provider, phone layout |
| Loss at a form step | The fields on that step and its error messages |
| A cliff in one browser or device only | The step's tracking and the page in that browser, before anything else |

The full list for each step, with ticks for the page, the data to read and evidence beyond counts, is in `references/steps.md`.

The checks on the analysis itself are in `references/checks.md`. Run the definition and counting groups before the script, the splitting and comparing groups with it, and the rest before writing. It also holds what a pattern across segments means and how to write a lead that can be proven wrong.

## Mix or rate
A total rate can fall with no step getting worse, because more people came from a weak segment.
- Work out the rate for each segment in both periods.
- If each held and the total fell, it is mix. The answer lies in traffic.
- If the segments fell, it is the funnel.
- If a segment rose while the total fell, say so in the first line, or someone will undo a good change.

## Places a careless read misses
- Express payment that jumps over cart and checkout and looks like a leak.
- People who add on a phone and buy on a laptop. The phone looks worse than it is.
- Returning buyers who go straight to checkout, lifting its rate.
- A step event sent on page load, so reloading counts again.
- An A/B test running on the step during the period.
- Staff and test orders.
- A log in wall that starts a new session.
- Consent. People who decline vanish from step one, not from step three.
- Averages over weekdays and sale days.
- Segment hunting. Twenty splits will show a gap by chance. Ask for it again in the next period.

## Judge the finding
Nobody changes a page for it until the counts, tracking and leak lines hold. If evidence or prize is thin, call it a lead to test. A step that is plainly broken is repaired, not tested.

| Part | Holds when |
|---|---|
| Counts | Plausibility list passed, one definition |
| Tracking | Leaking step tested by hand on two devices |
| Leak | Real gap or a dated fall, repeated in a second period |
| Evidence | Two kinds beyond counts |
| Prize | Upper bound and careful case with sums |

## Illustration, a sign up on two screens
A made up language app lets people begin a lesson before they create an account. All numbers here are illustrative.
- Steps. Language chosen, first lesson done, account made, back the next day.
- 1,000 choose, 600 finish, 240 make an account, 120 return. The largest loss is at the first step by count, the worst rate is at the account.
- The account step is not free to move. Asking earlier would show a better account rate and may lose learners before the lesson.
- So the number to judge is people back the next day out of 1,000, not the rate of any single step.

## Confirm with the owner, only when it changes the work
- **Which last step counts.** Recommend money or an accepted lead, not a click.
- **People or sessions.** Recommend sessions for one visit funnels, people for the rest.
- **What changed on this page lately.** Recommend asking before looking for deep causes.

## Rules that matter
- Never average step rates across segments. Add the counts, then divide.
- A low rate at the top of a funnel is normal. The count lost there is large and the fix is rarely on that page.
- Compare segments over the same dates.
- A gap marked as possible noise is not a finding. Collect more data or leave it.
- The prize is an upper bound. No fix closes the whole gap.
- This skill finds the leak. Fixing the page is conversion work, and a test is the way to prove a fix.

## Output format
Funnel, comparison, candidates and actions are tables. The rest is short bullets.
1. **Answer.** The leak, for whom, what it may be worth, how sure.
2. **Definition** in two lines.
3. **Script output.**
4. **Splits**, only those that changed the answer.
5. **Candidates compared** and why the chosen one wins.
6. **Prize**, both cases, with sums.
7. **What was seen at the step**, on phone and desktop.
8. **Leads to test.** Number, lead, evidence for, what would show it wrong, who, effort.
9. **What does not hold, what was not checked, still open.**

When a source is missing, print it. `skipped: payment provider report, no access. Declines cannot be told from people who left.`

## Done means
Counts passed the list, the leak was seen in two periods or has a date, the step was done by hand, the prize has two cases, and at least one lead has a test and an owner.

## Related skills
- The step looks broken. `tracking-debugging`.
- Store steps are missing. `ecommerce-tracking`.
- The whole funnel shrank evenly. `traffic-drop-analysis`.
- A funnel over days or by person. `ga4-bigquery`.
- Weak traffic at the top. `attribution-analysis`.
- Telling others. `analytics-reporting`.

## Limits
Say what the counts are and where they came from. The comparison tests the gap between two rates at one step. It does not account for testing many segments at once, so treat one surprising segment among many as a lead to check. The script reads counts. It cannot tell why people left.
