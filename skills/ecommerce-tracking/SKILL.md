---
name: ecommerce-tracking
description: Plan, write and check GA4 ecommerce tracking for an online store, covering the event sequence from product view to purchase and refund, the items array, the data layer pushes, one definition of revenue, repeat purchase protection and a script that validates a purchase payload. Use when asked to set up ecommerce tracking or enhanced ecommerce in GA4, track purchases, add to cart or checkout steps, write the purchase dataLayer push, fix missing or doubled revenue in GA4, track refunds, or set up store tracking on Shopify, WooCommerce or a custom shop.
metadata:
  version: 1.1.0
---

# Ecommerce tracking

Store tracking has one job. The orders and revenue in analytics should match the store closely enough to steer by. This skill sets the events, the exact payloads and the checks that keep a purchase from being lost or counted twice.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **The store is the record.** GA4 is never quoted as revenue without the gap beside it.
- **Ask first**
  - Any test order. It can send mail, take stock and reach the warehouse.
  - Changing checkout or theme code, or a plugin's setting.
  - Changing the revenue definition or the id rule on a running store.
  - Sending customer details to any platform.
- **Never**
  - Enter payment details.
  - Put a name, email, address, phone or card data in a push.
  - Send `0` or a made up value where the real one is missing.
  - Rebuild a missing purchase from page text.
- **Where facts come from.** The order record, then the platform's settings and help pages, then the pushes seen in the console, then reports. If the cart total and the order total differ, the order wins and the reason is found.

## 0. Start
1. The platform and who controls the checkout. Hosted checkout, plugin or custom code.
2. How people pay. Card on site, or a redirect to a payment provider and back.
3. What revenue means here. With tax or without, with shipping or without, before discounts or after.
4. What is tracked today and how far GA4 is from the store's own order count.

**The platform decides who can send what.**

| Store | Views and cart from | Purchase from | First risk |
|---|---|---|---|
| Hosted checkout | Theme or data layer | Platform's own events | Two systems with different ids |
| Plugin store | Plugin data layer | Plugin or server | Two plugins both sending purchase |
| Custom shop | Templates | Confirmation page or server | Reload repeats |
| Headless | Front end code | Server | Lost client id, so lost source |
| Subscription box | Site for the first order | Server for renewals | Renewals credited to Direct |
| Digital goods and tickets | Site | Payment webhook | Buyer never returns |

**The catalogue decides the id.** One feed, one id rule. If ads run on the product feed, the feed's id wins.

## The method
1. **Write the revenue definition** in one sentence. Tax, shipping, discount, gift cards, refunds, currency.
2. **Look at what is already sent.** Walk the whole path with the console open and write down every push and every `purchase` request, with its source.
3. **Pick the events** from the table. Launch rows first.
4. **Settle the ids.** Item id, order id, currency.
5. **Write each push** with real field names from the store.
6. **Fire `purchase` from the confirmed order**, once.
7. **Choose repeat protection** from the four levels in the reference.
8. **Handle the payment redirect.** Unwanted referral entry, and a server route for buyers who do not return.
9. **Validate the payload** with the script, even when it looks right.
10. **Run the test orders.**
11. **Reconcile seven days** by order id.
12. **Add the next phase** only when step 11 passes.

## The events
| Event | Fires when | Must carry | Phase |
|---|---|---|---|
| `view_item` | A product page is shown | `currency`, `value`, `items` | Launch |
| `add_to_cart` | An item is added | `currency`, `value`, `items` | Launch |
| `begin_checkout` | Checkout starts | `currency`, `value`, `items` | Launch |
| `purchase` | The order is confirmed | `transaction_id`, `currency`, `value`, `items` | Launch |
| `view_item_list` and `select_item` | A list is shown, a product is picked from it | `item_list_name`, `items` | Next |
| `view_cart` and `remove_from_cart` | The cart is opened, an item is removed | `currency`, `value`, `items` | Next |
| `add_shipping_info` and `add_payment_info` | Those checkout steps are completed | `shipping_tier` or `payment_type` | Next |
| `refund` | An order is refunded | `transaction_id`, and `items` for a part refund | Next |

Each item needs `item_id` or `item_name`. Send both, plus `price`, `quantity`, `item_brand` and `item_category` where known.

Every event with its timing, fields and traps, the item fields, platform routes and ten test orders are in `references/events.md`.

To audit a running store, work through `references/checks.md`. It holds 74 checks with fault and fix, what to run first by type of store, how to read the gap and a launch week plan.

## The purchase push
```js
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({ ecommerce: null });   // clear the previous ecommerce object
window.dataLayer.push({
  event: "purchase",
  ecommerce: {
    transaction_id: "10482",
    value: 129.90,
    currency: "USD",
    tax: 10.40,
    shipping: 5.00,
    coupon: "WELCOME10",
    items: [
      { item_id: "SKU-204", item_name: "Oak side table", item_brand: "Northwood", item_category: "Tables", price: 89.95, quantity: 1 },
      { item_id: "SKU-311", item_name: "Table lamp", item_brand: "Northwood", item_category: "Lighting", price: 39.95, quantity: 1 }
    ]
  }
});
```

Google's reference sets `value` to the items total and sends `tax` and `shipping` beside it. Whatever you choose, choose once.

**Tick for each launch event**
- [ ] The old `ecommerce` object is cleared first.
- [ ] It fires after the action worked, not on the click.
- [ ] `value` equals the sum of price times quantity of its items.
- [ ] Currency is there every time value is.
- [ ] Ids equal the feed's and stay the same through the path.
- [ ] Quick add, bundle, upsell and express wallet send it too.
- [ ] A phone and a second language give the same push.
- [ ] No customer data anywhere in it.

## The payload checker
Save the pushed object as JSON and run this from the skill's folder. Two samples are in `assets`.

```
$ python scripts/check_purchase.py assets/sample-purchase-bad.json
Level  Finding
WARN   transaction_id is a number. Send it as text so leading zeros survive.
ERROR  currency is 'usd'. Use a three letter code in capitals, such as USD.
ERROR  value is '129.90'. Send a number, not text.
ERROR  Item 2 price is '39.95'. Send a number.

Items               2
Errors and warnings 3 and 1
Verdict             Fix the errors. This purchase would be lost or wrong in GA4.
```

Use `python3` where `python` is not found.

The checker reads one payload. Read these yourself.
- Is `value` the definition you wrote, or just a valid number.
- Does the coupon lower `price`, `value` or both.
- Are free gifts in `items` with price 0.
- Does a bundle send its parts or itself, the same way every time.

## Why GA4 and the store disagree
| Sign | Usual cause |
|---|---|
| GA4 has fewer orders | Visitors declined cookies, a blocker stopped the tag, or the buyer never came back from the payment page |
| GA4 has more orders | The confirmation page fires again on reload, or two tags send the purchase |
| Order counts match, revenue differs | Tax, shipping or discounts are in one number and not the other, or a currency is missing |
| Sales credited to the payment provider | The provider is not on the unwanted referrals list |
| Products show as `(not set)` | The `items` array is empty or the ids differ between events |

## Platform notes
- **Hosted checkouts** such as Shopify run tracking inside the platform's own pixel or app settings. An ordinary container does not see the checkout pages, so use the platform's route for checkout and purchase events.
- **Plugin stores** such as WooCommerce usually get the data layer from a plugin. Check that the plugin and hand made tags do not both send the same event.
- **Custom shops** should push from the server rendered confirmation, keyed to the order, so a reload renders no second push.

## Decisions
**Where should the purchase come from**

| Situation | Choose |
|---|---|
| Card on site, buyers land on a confirmation page | Page, printed once by the server |
| Over about 5 percent of orders use a redirect or delayed payment | Server, with client id and session id saved at checkout |
| Bank transfer or pay later that can fail | Decide if an order or a payment is the sale. Send then |
| Renewals | Server, as a separate event or with a type, never mixed into campaign results |
| Both page and server already send | Pick one for GA4. Keep both for ad platforms only with a shared id |

**What goes into value**

| Used for | Usual choice |
|---|---|
| Comparing with finance | Finance's own definition |
| Ad bidding | Without tax and shipping, so the platform chases product revenue |
| Margin bidding | A margin figure for ads only, never in the GA4 purchase, and never visible in page code |

## Places a careless setup misses
- The wallet button on the product page that skips the cart.
- The post purchase upsell that adds to an order already sent.
- Orders created by staff or by phone, which open the same confirmation page.
- Draft and test orders.
- The order status page opened again from the mail.
- A price list by country with one currency hard coded.
- Products without a brand or category, which vanish from grouped reports.
- Prices in cents from the platform's code.
- The side cart that counts as a cart view on every add.
- A page cache that serves one buyer's push to the next.

## Judge the tracking
Report no revenue from GA4 until the purchase, money and agreement lines hold. One repeated order id means the purchase line does not. Name a gap in the others beside the number.

| Part | Holds when |
|---|---|
| Purchase | Right source, once, unique id, all ten test orders as expected |
| Money | Written definition, right type and currency, within 1 percent on matched orders |
| Items and ids | Same id from feed to purchase, category and brand filled |
| Path | All launch events, all routes into the cart |
| Redirects and refunds | Source kept, refund decision written |
| Agreement | Seven days matched by id, share known and explained |

## Fix order
- **Quick.** Provider on unwanted referrals, currency code, id as text, second plugin off.
- **Small.** Clear the object, value from the order, missing brand and category.
- **Medium.** One time print on confirmation, quick add and wallet events, one id rule.
- **Large.** Server purchase and refunds, list and promotion events.
- **Needs approval.** Test orders, checkout code, a new value definition.

The method and the proof for each fix are in `references/checks.md`.

## Illustration, a brand that sells in colours and sizes
A made up shoe brand sells in many colours and sizes on its own site and in shops. The numbers are illustrative.
- One shoe, 8 sizes, 5 colours, 40 variants. The feed lists variants, so `item_id` is the variant.
- The product page opens on a colour with no size. Send the colour's id as agreed in writing, not a different one each time.
- A pair at 110 with 10 off and quantity 2 is `price` 100, `discount` 10, `quantity` 2, `value` 200.
- Shop sales stay out of GA4 and out of the comparison.

## Confirm with the owner, only when it changes the work
- **What is revenue.** Recommend finance's version for reports, without tax and shipping for ads.
- **May test orders be placed.** Recommend three to start, in test mode.
- **Are refunds sent or footnoted.** Recommend a footnote at launch.
- **Which plugin owns tracking.** Recommend the one already sending most events correctly.

## Rules that matter
- Never read prices from the visible page text. Take numbers from the order data.
- A free order keeps `value` at 0. A missing value stays missing and is logged, never sent as 0.
- Use the same `item_id` in every event and in the product feed.
- Refunds made in the back office reach GA4 only if something sends them. Decide whether GA4 revenue is before refunds and say so on every report.
- GA4 will never match the store to the last order. The store is the record of revenue. GA4 explains where it came from.

## Output format
Event table, test orders and actions are tables. Findings are bullets with the push or request as proof.
1. **Brief** and the revenue sentence.
2. **What is sent today**, by source, with doubles marked.
3. **Event table**, launch and next.
4. **Pushes as code** for launch.
5. **Id, repeat and redirect rules.**
6. **Checker output.**
7. **Test orders.** Order, expected, seen, pass or not run.
8. **Actions.** Number, action, who, effort, expected effect.
9. **What does not hold, seven day comparison, still open.**

When a source is missing, print it. `skipped: checkout access, not given. Purchase route taken from the platform's name only.`

## Done means
Ten test orders behave, no id repeats in seven days, matched orders agree on value within 1 percent, the capture share is written down and the store owner knows which number is revenue.

## Related skills
- Build the tags. `gtm-setup`, with the pushes.
- Match a week. `data-reconciliation`, with both lists.
- Send to ads. `conversion-tracking`.
- Server purchase. `server-side-tracking`.
- Read the checkout. `funnel-analysis`, once the purchase and path lines hold.

## Limits
Say which platform facts were checked on the live store and which were assumed. Platform checkout rules change, so confirm the current route in the platform's own settings. The checker validates one payload. It does not prove the event fires on every order.
