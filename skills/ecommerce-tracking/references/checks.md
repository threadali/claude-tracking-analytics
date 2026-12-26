# Store tracking checks

Use these to audit a running store or to sign off a new build. `scripts/check_purchase.py` reads the shape of one payload. Everything here needs someone to walk the shop, open the order record or compare two lists. Record each id as `pass`, `fail`, `na` or `unchecked`, with the product, order number or address used.

## Contents
Definition D1 to D7. Lists and products V1 to V9. Cart C1 to C9. Checkout K1 to K8. Purchase P1 to P12. Items and ids I1 to I9. Source and payment S1 to S6. Refunds and changes R1 to R6. Agreement with the store A1 to A8. By type of store. Reading the gap. Fix methods. Launch week. When a platform or theme changes.

## Definition
- [ ] **D1. Revenue is one written sentence.** Tax, shipping, discounts, gift cards, refunds. Fault, two people give two answers. Fix, finance picks, one line goes on every report.
- [ ] **D2. The live payload follows the sentence.** Take three real orders with tax and a coupon. Fault, `value` holds tax though the sentence says it does not. Fix, map the right order field.
- [ ] **D3. An order is defined.** Placed, paid or shipped. Fault, unpaid bank transfers counted as sales. Fix, one moment, used by both sides.
- [ ] **D4. Gift cards have a rule.** Bought, or spent. Fault, counted at both. Fix, count one and write it down.
- [ ] **D5. Shipping only and zero orders have a rule.** Fault, free samples lift the order count and lower the average. Fix, keep them, with a type, or leave them out on both sides.
- [ ] **D6. Currency has a rule.** Sent as paid, reported in one. Fault, a converted value sent with the original code. Fix, value and code from the same order field.
- [ ] **D7. Trade and retail are told apart if both exist.** Fault, one large trade order moves the average. Fix, a customer type.

## Lists and products
- [ ] **V1. `view_item` fires on each product template.** Standard, bundle, sold out, pre order. Fault, a special template is silent. Fix, add it there.
- [ ] **V2. It fires in the quick view window.** Fault, products bought without a view, so rates pass 100 percent. Fix, send it when the window opens.
- [ ] **V3. It carries the price shown.** Look at one product on sale. Fault, the old price. Fix, the current price, with `discount` for the difference.
- [ ] **V4. Changing size or colour follows the written rule.** Fault, each click adds a view. Fix, send once for each page, or once for each variant, not by accident.
- [ ] **V5. Recommended products are not counted as viewed.** Fault, `view_item` with eight items. Fix, `view_item_list` for those.
- [ ] **V6. `view_item_list` holds what was on screen.** Fault, the whole category in one hit. GA4 takes up to 200 items in one event. Fix, send by screen or by row.
- [ ] **V7. The list name survives to the cart.** Pick from "Sale", add it, read the push. Fault, empty. Fix, keep the last list for each item in the session.
- [ ] **V8. List names are few and fixed.** Fault, the product's own name is in the list name. Fix, a short list such as category, search, related, home.
- [ ] **V9. Search sends its term, with nothing private.** Fault, people type emails and order numbers. Fix, drop terms with an at sign or long digits.

## Cart
- [ ] **C1. Every add route sends `add_to_cart`.** Product page, quick add, bundle, wish list, buy again, upsell. Fault, only the main button. Fix, hang it on the cart's own success reply.
- [ ] **C2. A refused add sends nothing.** Try more than the stock. Fault, an event for a product not added. Fix, wait for the reply.
- [ ] **C3. `quantity` is the number added.** Have 1, add 2. Fault, 3. Fix, the difference.
- [ ] **C4. Changing quantity in the cart is counted.** Fault, neither add nor remove. Fix, send the difference with the right event.
- [ ] **C5. Removal sends the product removed.** Fault, the whole cart. Fix, one item.
- [ ] **C6. Free gifts are marked.** Fault, added by the shop and counted as intent. Fix, leave them out here, keep them at price 0 in the order.
- [ ] **C7. A restored cart is not an add.** Fault, returning visitors "add" again on load. Fix, no event on restore.
- [ ] **C8. Subscription and one time purchases are told apart.** Fault, one product at two prices with no reason shown. Fix, a variant or an item parameter.
- [ ] **C9. Phone layout sends the same.** Fault, the sticky button is another component. Fix, same success hook.

## Checkout
- [ ] **K1. `begin_checkout` fires on every way in.** Cart page, side cart, wallet button, "buy now". Fault, more purchases than starts. Fix, add the missing way.
- [ ] **K2. It fires once for each attempt.** Fault, at each step or at each error. Fix, on entry only.
- [ ] **K3. Shipping and payment steps fire on completion.** Fault, when the section opens. Fix, on accept.
- [ ] **K4. Guest and signed in buyers both pass.** Fault, saved addresses skip the step and its event. Fix, send it with the saved choice.
- [ ] **K5. `payment_type` comes from a short list.** Fault, card digits or free text. Fix, map to card, wallet, bank, later.
- [ ] **K6. Checkout errors are visible to you.** Declined, address refused, coupon refused. Fault, nobody knows how many. Fix, one `checkout_error` event with a type, never the full message.
- [ ] **K7. The checkout runs your consent choice.** Fault, a second domain that asks again or not at all. Fix, `consent-mode`.
- [ ] **K8. The checkout address is on the domain list.** Fault, a new session on arrival. Fix, the list, then test the link.

## Purchase
- [ ] **P1. One route is the owner.** Page, platform event or server. Fault, two. Fix, choose, turn the other off.
- [ ] **P2. Card on site sends one.** Fault, none. Fix, `tracking-debugging`, link by link.
- [ ] **P3. Each other payment method sends one.** Fault, one has none. Fix, a return page or a server route.
- [ ] **P4. A declined payment sends none.** Fault, sent on the click. Fix, from the confirmed order.
- [ ] **P5. Reload sends none.** Fault, a second hit with the same id. Fix, print once.
- [ ] **P6. The mail link and the order status page send none.** Open both the next day. Fault, repeats spread over a week. Fix, the flag lives with the order, not in the browser.
- [ ] **P7. The id is text and is the number the customer sees.** Fault, an internal key nobody can look up. Fix, the order name or number, without a changing prefix.
- [ ] **P8. No order is without an id.** Sort a week by id. Fault, blanks. Fix, find the route that sends them.
- [ ] **P9. `value` is a number with a point.** Fault, `1.299,00` read as 1.299. Fix, from the database field, not the printed price.
- [ ] **P10. Coupons are recorded as typed codes, without personal ones.** Fault, a code holding the customer's name. Fix, the campaign's name instead.
- [ ] **P11. An upsell after payment is handled.** Fault, lost, or sent as a second order with the same id. Fix, its own id with a suffix agreed in writing, or the order updated by the server.
- [ ] **P12. Staff and test orders are left out.** Fault, phone orders typed in by staff count as web sales. Fix, a filter on the order's channel.

## Items and ids
- [ ] **I1. One id rule from feed to refund.** Follow one product through view, add, checkout, purchase and the feed. Fault, a parent id in one and a variant in the next. Fix, one rule, written.
- [ ] **I2. The id does not change by language or country.** Fault, each store view has its own. Fix, the shared code.
- [ ] **I3. Sum of price times quantity equals `value`, or the reason is written.** Fault, an order discount is in one and not the other. Fix, spread it over the items or show it as the coupon.
- [ ] **I4. `price` is for one unit.** Fault, the line total, so quantity 3 counts nine times. Fix, divide.
- [ ] **I5. Names are stable.** Fault, a season word added to the name splits its history. Fix, report by id.
- [ ] **I6. Category comes from one tree.** Fault, the category by which the visitor arrived. Fix, the product's main category.
- [ ] **I7. Brand is filled.** Fault, blank for own label. Fix, the shop's name.
- [ ] **I8. Bundles are sent one way.** Fault, a bundle in the cart and its parts in the order. Fix, choose, then test one.
- [ ] **I9. Extra item parameters have a use.** Fault, ten sent, none registered. Fix, keep those that a report shows.

## Source and payment
- [ ] **S1. Payment providers are not a source.** Read a week of purchases by source. Fault, a provider's or bank's domain. Fix, unwanted referrals.
- [ ] **S2. Bank confirmation pages are covered too.** Fault, only the main provider was listed. Fix, add from the report, then look again monthly.
- [ ] **S3. Buyers who close the tab are counted.** Fault, orders in the store with no purchase, all by redirect. Fix, a server route.
- [ ] **S4. The server route carries client id and session id.** Fault, sales appear with no source. Fix, save both on the order at checkout.
- [ ] **S5. Consent travels with the order.** Fault, the server sends for people who declined. Fix, a stored choice.
- [ ] **S6. Delayed payments keep their first source.** Fault, credited to the day the payment cleared, as Direct. Fix, send at order time, or accept and footnote.

## Refunds and changes
- [ ] **R1. The decision is written.** Sent, or footnoted. Fault, some are sent and nobody knows which. Fix, all or none.
- [ ] **R2. Full refunds use the order's id and currency.** Fault, the refund's own number. Fix, the original order id.
- [ ] **R3. Part refunds carry items or an amount.** Fault, the whole order is taken off. Fix, the lines refunded.
- [ ] **R4. Cancelled orders are treated the same way each time.** Fault, stock cancellations stay as revenue. Fix, a refund event or a footnote.
- [ ] **R5. Edited orders are known.** Fault, staff add an item later and the store's total grows. Fix, compare on the original total.
- [ ] **R6. Exchanges are not a refund and a new sale by accident.** Fault, order count rises with each exchange. Fix, exclude by type.

## Agreement with the store
- [ ] **A1. Seven full days are matched by order id.** Fault, only totals compared, where a loss and a double cancel out. Fix, the order matcher in `data-reconciliation`.
- [ ] **A2. The time zones are the same.** Fault, orders near midnight sit on two dates. Fix, set or state it.
- [ ] **A3. Missing orders are split by payment method, device and browser.** Fault, "consent" named without a look. Fix, the split tells you which.
- [ ] **A4. Extra orders in GA4 are read one by one.** Fault, repeats, tests, or a staging shop. Fix, by cause.
- [ ] **A5. Matched orders agree on value.** Fault, off by a steady percent. Fix, D2.
- [ ] **A6. The share caught is steady by day.** Fault, a step on one date. Fix, the change log.
- [ ] **A7. Item quantities agree for the five best sellers.** Fault, orders match and items do not. Fix, I4 or I8.
- [ ] **A8. The share is printed beside GA4 revenue.** Fault, reported as if it were the till. Fix, one footnote.

## By type of store

| Store | Run first | The usual surprise |
|---|---|---|
| Hosted checkout | P1, I1, K8 | The theme sends one id and the checkout another |
| Plugin store | P1, P5, P9 | A payment plugin sends its own purchase |
| Custom shop | P4, P5, D2 | The event sits on the pay button |
| Fashion and shoes | I1, V4, R3 | Returns are large and nobody shows them |
| Food and daily goods | C3, C4, P11 | Weighed items change price after the order |
| Tickets and digital goods | S3, P3 | Many buyers never see the confirmation page |
| Subscription | C8, D3, S4 | Renewals look like new sales with no source |
| Trade shop | D7, P12, D3 | Orders on account are paid months later |
| Several countries | D6, I2, P9 | One currency typed into the template |

## Reading the gap
Judge by pattern first, then by size.
- **Missing evenly** across methods, devices and days. Consent and blockers. Compare with the share who decline.
- **Missing by payment method.** A redirect. Fix this first, since it is a real fault and usually a simple one.
- **Missing by browser.** A script error or shortened cookies. Open that browser.
- **Missing by hour.** An outage or a cache rebuilt at night.
- **Extra orders, same id.** Confirmation page.
- **Extra orders, new ids.** Tests, staff, staging.
- **Orders right, revenue wrong.** Definition or number format.

## Fix methods, smallest first
1. **Provider as source.** Add the domains. Past sales stay as they are. Proof, one real return keeps its `sid`.
2. **Second sender.** Turn off the tracking option in the app or plugin that sends less. Proof, one `purchase` in the log. Annotate, since revenue will fall to the true level.
3. **Format of value.** Map the raw field. Proof, the checker plus one order over a thousand.
4. **Repeat on reload.** The server prints the push only while a flag on the order is unset, then sets it. Set the flag after the push is confirmed as printed, and test with a page cache on.
5. **Id rule.** Pick the feed's id. Change all events in one release, never one by one. Item reports break at that date, so annotate.
6. **Missing routes into the cart.** Hook the cart's success reply, which all buttons share. Proof, C1 on each button.
7. **Server purchase.** Run beside the page version into a test property for a week, compare by id, then swap in one step.
8. **Needs approval.** Test orders, checkout code, a new definition, sending refunds for past orders.

## Launch week
- **Day 0.** Ten test orders pass. Note the time.
- **Day 1.** First twenty real orders matched by hand. Look at id, value, currency and items.
- **Day 2.** Purchases by source. No payment provider, no own domain.
- **Day 3.** By payment method and device. No method at zero.
- **Day 7.** Full match by id. Write down the share caught.
- **Day 14.** Ad platforms against the store. Refund rule tested on a real refund.
- **Day 30.** Same match again. The share should hold within a few points.

## When a platform or theme changes
Run P1 to P6, C1, K1 and I1 on the new version before it is live. Keep an export of the last good payload to compare. Ask the developer which templates and apps changed, since a new cart app is as likely to break tracking as a new theme.
