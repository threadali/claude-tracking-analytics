# What to look at, step by step

Use after the script has named the leak. Open the step on a phone and on a desktop, do it yourself, and record what was seen. A tick means seen. Each fault is a lead to test, not a proven cause.

## Before any step, is the count right
1. Do the step yourself and see its event arrive once.
2. Can people reach the next step without this one. Express wallet, deep link, saved cart, log in.
3. Is the event sent on every version of the page. Language, device, test variant.
4. Does the unit match. Sessions at one step and people at another cannot be compared.
5. Did the step's definition change in the period.

## Landing to product or offer
- [ ] The page answers the ad or query that brought people.
- [ ] The first screen on a phone says what it is, for whom and what to do.
- [ ] The next step is a visible button, not a menu item.
- [ ] The page is usable within a few seconds on a phone connection.
- [ ] Nothing covers it. Banner, pop up and chat together are a common wall.
- Split by channel first. A weak average here is often one channel of people who were never buyers.

## Product to cart
- [ ] Price, delivery cost, delivery time and returns can be seen without a click.
- [ ] Sizes and colours show what is in stock before the button.
- [ ] The button says what happens, and after pressing it something visibly happens.
- [ ] Photos load and can be enlarged on a phone.
- Data. Rate by product, stock state, price band. A handful of popular products out of stock can be the whole leak.

## Cart to checkout
- [ ] No cost appears here for the first time.
- [ ] No account is needed before checkout.
- [ ] The coupon field does not send people away to look for a code.
- [ ] The cart is still there on return and after log in.
- Data. Cart value bands. A dip just under the free delivery line is a finding.

## Checkout details
- [ ] Only needed fields, right keyboard on a phone, autofill works.
- [ ] Errors sit beside the field, say how to fix it, and keep what was typed.
- [ ] Addresses and phone numbers from every country sold to are accepted.
- [ ] Guest checkout is the plain choice.
- Data. `form_error` by field. Time on the step. Return visits to it.

## Payment
- [ ] The methods people in that country expect are there.
- [ ] A declined card gives a clear message and a second chance with the cart kept.
- [ ] The bank check works inside phone apps' browsers.
- [ ] Returning from the provider lands on the confirmation.
- Data. Attempts, declines and successes from the payment provider, by method and device. Compare with GA4 before blaming the page.

## Lead form
- [ ] The form says what happens after sending and when.
- [ ] Each field is used by someone. Ask sales which.
- [ ] A phone number is optional or its need is explained.
- [ ] The send works with a blocker on and after an error.
- [ ] The spam check does not stop real people.
- Data. Starts, errors, sends, accepted by sales. A shorter form can lift sends and lower acceptance, so read both.

## Sign up and first use
- [ ] The confirmation mail arrives within a minute and not in spam.
- [ ] Log in with another account works.
- [ ] The first screen after sign up has one clear thing to do.
- [ ] Nothing asks for a card without saying why.
- Data. Time from account to first useful action. The share that never comes back after day one.

## Evidence beyond counts
| Evidence | Tells you | Weak point |
|---|---|---|
| Session recordings of people who left at the step | What they tried | Consent, small sample. Watch about 20, note repeats |
| Error log for the page | What broke | Not every error matters |
| Support tickets and chat | Their words | Only those who asked |
| One question on exit | Why, in short | Few answer |
| Five people doing the task while you watch | How it goes wrong | Not a rate |
| Payment provider's report | True declines | Own definitions |
