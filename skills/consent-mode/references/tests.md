# Consent tests in the browser

Use a new profile for each run, no extensions, the network log preserved, and the storage panel open. Write what was seen, not what was expected.

## Set up
1. Clear cookies and storage for the site, or use a new private window for each test.
2. Start tag manager preview if the container is yours. Also run each test once without it.
3. In the network tab filter on `collect` for GA4, and look at all requests to other hosts once with no filter.
4. For another region, use the banner tool's own preview by country if it has one.

## The test sheet
| # | Do | Google requests | Other vendors | Cookies |
|---|---|---|---|---|
| 1 | Load, touch nothing, scroll, wait 30 seconds | Basic, none. Advanced, `gcs=G100` | None | Only necessary ones |
| 2 | Accept all | `gcs=G111` on the same page | Fire once each | Analytics and ad cookies appear |
| 3 | Reject all in a new window | As test 1 | None | Only necessary ones |
| 4 | Analytics only | `gcs=G101` | None | Analytics cookies only |
| 5 | Marketing only | `gcs=G110` | Fire | Ad cookies only |
| 6 | Accept, go to a second page | `G111` from the first request | Fire | Unchanged |
| 7 | Accept, then reopen settings and withdraw | Denied from then on | Stop | Vendor cookies cleared, or the gap is noted |
| 8 | Close with the X or press Escape | As the owner decided, normally as reject | None | Only necessary ones |
| 9 | Enter on a deep page with campaign tags, then accept | The page view keeps the source | Fire | As test 2 |
| 10 | Come back the next day | Saved choice from the first request | As saved | No second banner |
| 11 | Phone width | As desktop | As desktop | As desktop |
| 12 | Banner script blocked or slow | Nothing granted | None | Only necessary ones |

## Reading gcs
Google's consent mode overview says `gcs` carries `ad_storage` and `analytics_storage`. It does not list the codes, so the readings here are what is seen in requests, not a published table. If a code and the preview's consent tab disagree, trust the tab.

`gcs` starts with `G1`, then one digit for ads and one for analytics. 1 is granted and 0 is denied.
- `G100` neither. `G101` analytics only. `G110` ads only. `G111` both.
- Two of the four signals, `ad_user_data` and `ad_personalization`, are not in `gcs`. Read them in the preview's consent tab.

## Reading the preview's consent tab
- The first event with a consent state is the default. It must come before any tag.
- On accept, an update appears as its own event. The state after it is what tags obey.
- Tags listed as not fired because of consent are correct before a choice.

## When a test fails
| Failed | Look at |
|---|---|
| 1, Google fires as granted | Default missing, late, or granted for this region |
| 1, a vendor fires | A tag outside the container, or with no requirement |
| 2, needs a reload | The banner saves but sends no update, or tags fire only on page load and have no trigger for the update |
| 2, fires twice | One trigger on page load and another on the update |
| 4, ad tags fire | Categories mapped wrongly |
| 6, first request denied | The saved choice is read after the tag. Raise the wait or read the cookie before the container |
| 7, cookies stay | Most tags do not clean up. List the names for the banner tool to remove |
| 9, source is lost | The first page view was held back and sent after a page change |
| 12, tags fire | The site falls back to granted. Must be denied |

## Where tags hide outside the container
Theme settings, store apps, embedded video, maps, chat, review widgets, fonts and script libraries on other hosts, a CRM's form script, an A/B testing tool, affiliate scripts, heatmap tools. For each, note host, purpose, cookies set, who added it, and the category the owner gives it.

## After launch
- Take the accept, reject and ignore shares from the banner tool each week for a month.
- Compare GA4 against the backend by day. The gap should settle at about the share that did not accept.
- If the gap is far wider than that share, people who said yes are being lost. Go back to tests 2, 6 and 9.
