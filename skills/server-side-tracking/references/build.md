# Build and run a server container

## Contents
Hosting. Subdomain. Web container. Server container. Ids. Match fields. Consent. Preview test. Launch. Monthly care. Purchase straight from the backend.

## Hosting
| Choice | Suits | You carry |
|---|---|---|
| Your own cloud project | A team that already runs one | Updates, scaling, billing alerts, logs |
| Managed tagging host | A marketing team with no engineer | A monthly fee, the vendor's limits and access to data |
| The store platform's built in server events | A shop that needs only its own events for one or two ad platforms | Little control over fields and consent |

- Ask any host. Region of the servers, who can read requests, what is logged and for how long, what happens at the limit.
- At least two instances for live traffic if you host it yourself, which is Google's own advice for Cloud Run. A single one can lose events when it stops or restarts.
- Turn request logging down once testing is over. Set a billing alert before launch, not after.

## Subdomain
- Something plain under the site's own domain, such as `data.example.com`. Google's first choice is a path on the site's own address, such as `example.com/metrics`, where the host allows it. The host's default address cannot set cookies for your site.
- Pointed at the host the way its own guide says. Certificate valid.
- Check the set cookie response. The analytics cookie should be first party and set by the server.
- Some browsers shorten cookies when the subdomain's address does not look related to the site's. Ask the host how it handles this and test on a phone.

## Web container
- The Google tag gets the server address in its `server_container_url` setting. One tag, not a second one beside it.
- Every event that needs a server copy carries `event_id`.
- Keep the direct route to GA4 off. The same event sent straight and through the server is counted twice.

## Server container
1. The GA4 client receives the request.
2. The GA4 tag passes it on to the property.
3. Each ad platform gets its own tag, from the platform's own template where there is one.
4. Triggers name the exact events. Never "all events" for an ad platform.
5. Secrets, such as access tokens, live here and nowhere in the web container.
6. A field list for each vendor. Remove what it does not need, such as full address query strings.

## Ids
- Orders. `order number` plus event name.
- Leads. The lead id the server returned.
- Others. A random id made once in the browser and pushed with the event.
- Same spelling, same letter case, text on both sides.
- Not a timestamp taken separately on each side.
- Event names must match as well. `Purchase` and `purchase` are two names on some platforms.

## Match fields
Only with consent, only what the platform asks for, only what the customer gave.
| Field | Prepare |
|---|---|
| Email | Trim, lowercase, SHA-256 |
| Phone | Digits with country code in the form the platform asks for, then SHA-256 |
| Browser and click ids | As they are, not hashed |
| Address and browser string | As they are, from the visitor's request, not the server's own |

An empty field is left out, never hashed.

## Consent
- The consent state travels in every request to the server container.
- Each server tag checks it. A server tag has no idea what the banner said unless it is told.
- Purchases sent from the backend carry the choice saved with the order.
- Test reject with both previews open. Ad platform tags on the server stay silent.

## Preview test
Open web and server previews side by side.
- [ ] The request arrives at your own subdomain.
- [ ] One client claims it.
- [ ] Each server tag fires once, only on its event.
- [ ] The outgoing request succeeded. Read the response, not only the tick.
- [ ] The visitor's address, not the server's, reaches the platform.
- [ ] The platform's test tool shows two copies and keeps one.
- [ ] Reject silences the ad tags on both sides.
- [ ] GA4 real time shows the right country. If all visits come from the server's city, the address is not passed.

## Launch
1. Two weeks of baseline.
2. GA4 through the server first. Hold a week. Sessions should not jump by more than a few percent.
3. One ad platform. Hold a week.
4. The rest.
5. Never in the same week as a new banner, checkout or campaign.
6. Way back. The former web container version, named and ready.

## Monthly care
- [ ] Errors and response times on the host.
- [ ] Bill against last month.
- [ ] Overlap of browser and server ids, with the script.
- [ ] Platform warnings on match fields or repeats.
- [ ] Token expiry dates.
- [ ] Container image or host version up to date.
- [ ] Conversions against the backend.

## Purchase straight from the backend
Sometimes a full server container is not needed. A store that only loses buyers on payment redirects can send one event from its order system.
- Save client id, session id, click ids and consent at checkout.
- Send on payment confirmed, once, with a queue that retries and does not repeat.
- Use the same order id as the browser event.
- Log what was sent and the answer for each order.
