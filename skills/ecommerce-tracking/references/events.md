# Store events in full

Every push clears the old object first with `dataLayer.push({ ecommerce: null })`. Prices are numbers for one unit after item discounts. `value` is the sum of price times quantity for the items in that event.

## Contents
Item fields. View and pick. Cart. Checkout. Purchase. Refund. Promotions. Platform routes. Test orders.

## Item fields
| Field | Type | Rule |
|---|---|---|
| `item_id` | text | The id in the product feed. Decide parent or variant once |
| `item_name` | text | Product name without the variant |
| `item_variant` | text | Size or colour |
| `item_brand` | text | One spelling |
| `item_category` to `item_category5` | text | Broad to narrow, the shop's own tree |
| `price` | number | One unit, after its own discount |
| `discount` | number | Off one unit |
| `quantity` | whole number | Never text |
| `index` | whole number | Position in the list |
| `item_list_id`, `item_list_name` | text | The list it was picked from |
| `coupon` | text | Item level only |

**Variant rule.** If the feed lists variants, send the variant id everywhere. If a product page opens before a size is chosen, send the default variant or the parent, and write down which.

## View and pick
- `view_item_list`. Once when the list appears, with the items on screen, not the whole catalogue. GA4 takes up to 200 items in one event, so split longer lists, and send ids, names, price and index only.
- `select_item`. The one item clicked, with the same list name. The click must not wait for the hit.
- `view_item`. On page load, and again when a variant with another price is chosen, if that matters to anyone. Decide once.
- `search` results are a list as well. Name it `Search results`.

## Cart
- `add_to_cart`. After the cart confirms. `quantity` is what was added, not what is now in the cart.
- `remove_from_cart`. `quantity` is what was removed. Changing 3 to 1 is a removal of 2.
- `view_cart`. The full cart. A side cart that opens after every add counts here only if you say so.
- Quick add buttons, bundles, upsells and "buy again" need the same event as the product page. These are the ones usually missed.

## Checkout
- `begin_checkout`. First checkout step on screen, or the express wallet button on the product page.
- `add_shipping_info`. When the step is completed, with `shipping_tier`.
- `add_payment_info`. When the method is accepted, with `payment_type` from a short list. Never a card detail.
- On a single page checkout these fire as sections are completed. Order can vary, so read them as a closed funnel with care.

## Purchase
- One for each order, from the order record.
- `transaction_id` is the number the customer sees, as text.
- `value`, `tax`, `shipping`, `currency`, `coupon` from the order.
- `items` from the order, not from the cart, which may already be empty.
- Optional and useful. `customer_type` as `new` or `returning`, decided by the store.

**Repeat protection, strongest first**
1. The server prints the push only once for each order and stores that it did.
2. The server sends the purchase itself.
3. The page stores the order id in first party storage and checks it. Fails across devices and cleared browsers.
4. GA4 and ad platforms remove repeats by order id. A net, not a plan, since each has its own limits.

**Buyers who never come back.** Send from the server when payment is confirmed, with the visitor's client id and session id saved at checkout, so the sale keeps its source. Without them the sale is counted and its channel is lost.

## Refund
- Full. `transaction_id`, `currency` and `value`.
- Part. The same plus the refunded `items` with quantity.
- Usually sent from the server on the store's refund event.
- Cancelled before dispatch is a refund too, if the purchase was sent.

## Promotions
- `view_promotion` and `select_promotion` for banners, with `promotion_name` and `creative_slot`. This replaces campaign tags on internal links.

## Platform routes
Read the platform's own current help before promising a route.
- **Hosted checkout.** Checkout and thank you pages often run only the platform's own event system. Theme code covers product and cart, the platform's events cover checkout and purchase. Make the ids agree across both.
- **Plugin store.** One plugin owns the data layer. Turn off analytics in the theme, the payment plugin and any marketing plugin that also sends `purchase`.
- **Headless shop.** The front end pushes views and cart. The server sends purchase and refund.
- **Marketplace.** No tag at all. Report it from its own exports.

## Test orders
| Order | Proves |
|---|---|
| One item, card | The basic push |
| Two items, one with quantity 3 | Value adds up |
| Coupon and free shipping | Discount treatment |
| Redirect payment, return to shop | Source is kept |
| Redirect payment, close the tab | The server route works |
| Second currency | Currency and value agree |
| Reload and reopen from the email | No second purchase |
| Declined card, then success | One purchase |
| Cookies rejected | Behaves as the consent plan says |
| Full and part refund | Refund events |

Use a test payment mode where it exists. Cancel and mark every test so it stays out of the revenue report.
