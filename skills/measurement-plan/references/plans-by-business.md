# Starter plans by business type

Each block is a starting point to cut down, not a list to install. Keep a row only when you can name the decision it feeds. K marks a key event. Names in Google's own spelling are used where one fits.

## Lead generation, one office or many
- **Decisions.** Which channel brings leads the sales team accepts. Which page or form to fix. Which service to promote.
- **KPIs.** Cost for each accepted lead. Lead rate. Share of leads accepted.

| Event | Fires when | Parameters | K |
|---|---|---|---|
| `generate_lead` | The server accepts a form | `form_name`, `service_type`, `value`, `currency` | yes |
| `phone_click` | A phone link is used | `link_location` | no |
| `booking_confirmed` | A slot is saved | `service_type`, `location_name` | yes |
| `form_error` | A send fails | `form_name`, `error_field` | no |
| `pricing_viewed` | The price section is on screen | `page_type` | no |

- **Outside GA4.** Accepted, rejected and won, from the CRM.
- **Trap.** Counting calls by clicks on a desktop, where most people read the number and dial.

## Online store
- **Decisions.** Which products and channels earn after costs. Where the checkout leaks. What to restock and push.
- **KPIs.** Revenue and margin by channel. Conversion rate by device. New customer share.
- **Events.** The store sequence in `ecommerce-tracking`, with `purchase` as the only key event at launch.
- **Add when it changes a decision.** `stock_alert_requested`, `size_guide_opened`, `filter_used` with the filter's name.
- **Outside GA4.** Margin, returns and repeat orders, from the store.
- **Trap.** Marking `add_to_cart` as a key event, then reporting it in the same total as orders.

## Subscription software
- **Decisions.** Which channel brings accounts that become paying. Which first steps predict staying.
- **KPIs.** Activated accounts for each channel. Trial to paid rate. Cost for each paying account.

| Event | Fires when | Parameters | K |
|---|---|---|---|
| `sign_up` | The account exists | `method`, `plan_name` | yes |
| `onboarding_completed` | The last set up step is saved | `days_since_signup` | no |
| `product_activated` | The account does the one thing that shows value | `activation_type` | yes |
| `purchase` | The first payment succeeds, from the server | `transaction_id`, `value`, `currency`, `plan_name` | yes |
| `demo_requested` | The request is accepted | `company_size` as a band | yes |

- **Outside GA4.** Renewals, upgrades and churn, from billing.
- **Trap.** Sending every in app click to a marketing property. Use a product tool for that.

## Publisher or media
- **Decisions.** Which topics and formats bring readers back. Where to ask for a subscription.
- **KPIs.** Returning readers each week. Newsletter sign ups for each thousand readers. Revenue for each thousand sessions.

| Event | Fires when | Parameters | K |
|---|---|---|---|
| `article_read` | A reader reaches the end area after a sensible time | `content_group`, `author_name`, `word_band` | no |
| `newsletter_signup` | The address is confirmed or accepted | `placement` | yes |
| `paywall_viewed` | The wall is on screen | `content_group` | no |
| `purchase` | A subscription is paid | `plan_name`, `value`, `currency`, `transaction_id` | yes |

- **Trap.** Page views as the KPI. They reward slideshows.

## Marketplace or directory
- **Decisions.** Which side of the market is short. Which categories to recruit in.
- **KPIs.** Searches that end in a contact. New active listings. Empty search share.
- **Events.** `search` with `search_term` and a `results_band`, `listing_contacted` K, `listing_created` K, `listing_published`.
- **Trap.** One lead total for both sides.

## Local business with walk in customers
- **Decisions.** Which service and area to promote. Whether ads bring calls and visits.
- **KPIs.** Answered calls, bookings, direction requests.
- **Events.** `booking_confirmed` K, `phone_click`, `directions_clicked` with `location_name`, `menu_viewed`.
- **Outside GA4.** Calls answered, visits, and actions on the map listing, from their own reports.
- **Trap.** Treating the site as the whole picture. Many customers never load it.

## Education, events and non profit
- **Decisions.** Which campaigns fill places or bring gifts.
- **KPIs.** Completed applications, paid registrations, first gifts and repeat gifts.
- **Events.** `application_started`, `application_submitted` K, `purchase` for tickets K, `donation_completed` K with `value`, `currency` and `gift_type`.
- **Trap.** Sensitive answers in form fields. Send only that a step was done.

## Writing a definition that survives
A definition is finished when two people would count the same number from it. Fill all seven.
1. **Name.** Qualified lead.
2. **Counts.** People, sessions, orders or events.
3. **Included.** Forms and calls accepted by sales within seven days.
4. **Left out.** Spam, job seekers, existing customers, tests.
5. **Dated by.** The day the lead arrived, not the day it was accepted.
6. **Read from.** CRM report named, with its filter.
7. **Owner.** One person who can change it, and the date of the last change.
