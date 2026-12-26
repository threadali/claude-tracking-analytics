# GA4 settings sheet

Work down the sheet. For each row record the value found, the value set, who set it and the date. Late marks what is lost when the row is skipped at launch.

## Contents
Account and property. Stream. Tag settings. Collection and retention. Data filters. Events. Dimensions. Attribution and channels. Links. Access.

## Account and property
- **Account owner.** The business, on a company login. Fault, an agency or personal address holds the only administrator role.
- **One property for one business.** Use a second one for staging. Fault, a property for each subdomain, which cuts every journey in two.
- **Time zone.** The one the finance or store report uses. Late, old days keep the old zone.
- **Currency.** The finance currency. GA4 converts other currencies sent with an event.
- **Industry and objectives.** They shape the default report menu only. Choose and move on.

## Stream
- **One web stream for one site**, subdomains included. Fault, two web streams on the same pages.
- **Address.** The live main domain.
- **Enhanced measurement**

| Toggle | Set to | Check |
|---|---|---|
| Page views | On | One for each load |
| Page changes based on browser history | On only if the app does not send its own | Five routes, five views |
| Scrolls | On | Low value, no harm |
| Outbound clicks | On | Your own second domain should not count as outbound once it is on the domain list |
| Site search | On, with your parameter name | Search for a test word and find `search_term` |
| Form interactions | Off unless tested | Often fires for search boxes and log in forms |
| Video | On for YouTube embeds | Nothing to check if there are none |
| File downloads | On | One test file |

- **Redaction.** Email redaction is on by default for new web streams, so confirm it on old ones, and list any query parameters that can hold names, tokens or ids. It is a net, not a fix. Remove the data at its source.

## Tag settings
- **Domains.** Every domain in the journey, spelt without a path. Include payment only if you control that page.
- **Internal traffic.** One rule for each office, agency and home worker with a fixed address. Workers with changing addresses need a browser setting or a cookie set by a staff link.
- **Unwanted referrals.** Payment, bank check, log in and booking providers. Take the list from the referral report, not from memory.
- **Session timeout.** Leave at the default unless visits are long and still, such as video lessons.
- **Consent.** Check the signals panel once the banner is live.

## Collection and retention
- **Event data retention.** 14 months. Late, already expired data does not return. A change takes about a day to start and covers data that has not expired yet.
- **Reset on new activity.** On, so the ids of active people do not expire while they keep coming back.
- **Google Signals.** A decision for whoever owns privacy. Write the reason either way.
- **Data from ad personalisation.** Switch off regions or purposes the business has not agreed to.

## Data filters
1. Create the rule that marks internal visits.
2. Leave the filter in Testing for about a week.
3. In a report or exploration, read the test filter name dimension. Only your own visits should carry it.
4. Set it to Active. It is permanent for that data.
5. Visit from the office and confirm you do not appear.

## Events
- **Key events.** Mark each from the plan. Set once per session for leads, once per event for orders. Google labels once per session as legacy. A change counts from that day on.
- **A new event can be marked before it first arrives** by typing its exact name.
- **Default value.** Leave empty for orders. A fixed value for a lead belongs in the event.
- **Create and modify rules.** None at launch.

## Dimensions
- **Event scope** for how something happened, such as `form_name`.
- **User scope** for a lasting trait, such as `customer_type`.
- **Item scope** for a product trait, such as `item_material`.
- **Metrics** for numbers to add up, with a unit.
- Name them as people will read them. "Form name", not `form_name_v2`.
- Do not register ids, timestamps or full addresses.

## Attribution and channels
- **Reporting model.** Data driven unless there is a written reason.
- **Lookback windows.** Not shorter than the usual time from first visit to sale.
- **Channel group.** Keep the default. Add a copy for partners or AI assistants, see `ai-traffic-tracking`.

## Links
- **BigQuery.** On day one. Daily export at least. Choose the region with care, it is fixed for the dataset. Late, nothing before the link.
- **Google Ads.** The right account number. Personalised advertising follows the consent decision.
- **Search Console.** Link, then publish its reports in the menu.
- **Merchant Center.** Stores only.

## Access
- Two administrators at the business. Agencies as editors, analysts or viewers.
- Groups before single addresses where the company uses them.
- A date in the calendar to review the list every six months.
