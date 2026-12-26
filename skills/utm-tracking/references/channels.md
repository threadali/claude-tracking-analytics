# How to tag each channel

Source is the place, medium is the kind, campaign is the push, content is the link. Copy the row, change the words in capitals.

| Link used in | source | medium | campaign | content | Watch for |
|---|---|---|---|---|---|
| Newsletter | `newsletter` | `email` | `202612_sales_THEME` | `hero_button`, `footer_link` | The sending tool may add its own tags. Turn one off |
| Automated email | `lifecycle` | `email` | `welcome_series` | `mail_2_button` | No date in the name, it runs all year |
| Transactional mail | `transactional` | `email` | `order_confirmation` | `track_order` | Never link to the purchase page itself with tags |
| Personal sales mail | `sales_team` | `email` | `outreach_SEGMENT` | `calendar_link` | No prospect name or address |
| Facebook or Instagram ad | `facebook`, `instagram` | `paid_social` | The ad campaign's name | The ad's name | Use the platform's own name fields, then check one live click |
| LinkedIn ad | `linkedin` | `paid_social` | As above | As above | Lead forms open no page, so no tag is read |
| TikTok ad | `tiktok` | `paid_social` | As above | As above | Clicks from inside the app may not keep cookies |
| Organic post | `linkedin` and so on | `social` | `202612_brand_THEME` | `post_link`, `first_comment` | Never `paid_social` on a boosted copy's organic link |
| Profile link | `instagram` | `social` | `profile` | `bio_link` | A link page in between needs tags on its own buttons |
| Google Ads | Automatic | Automatic | Automatic | None | Leave auto tagging on. Add manual tags only for other tools |
| Microsoft Ads | `bing` | `cpc` | The campaign's name | The ad id | An import from Google may carry `google` as source |
| Affiliate | `PARTNER` | `affiliate` | `partner_programme` | `banner_300` | The network may redirect and drop the tags |
| Influencer | `CREATOR` | `paid_social` or `social` | `202612_launch_THEME` | `story_1` | Paid or gifted decides the medium. Add a code for sales with no click |
| Podcast | `SHOW` | `audio` | `202612_THEME` | `episode_12` | Most listeners type the address. Use a short path that redirects with tags |
| Partner site | `PARTNER` | `referral` | `partnership` | `logo_link` | Only if you need the split. A plain link already shows as referral |
| Press | None | None | None | None | Do not ask an editor to add tags |
| QR on print | `flyer`, `packaging`, `poster` | `qr` with a custom channel, or `offline` | `202612_store_THEME` | `city_name` | Test the printed size at arm's length. Print cannot be edited, so point to a redirect you control |
| Text message | `sms_tool` | `sms` | `202612_sales_THEME` | `main_link` | Long links cost characters. Use a short link that keeps tags |
| WhatsApp or chat | `whatsapp` | `social` or a custom medium | `support`, `202612_THEME` | `catalog_link` | GA4 lists `whatsapp` as a social source, so even with `sms` it lands in Organic Social. A channel of its own needs a custom channel group |
| Push message | `web_push`, `app_push` | `push` | `202612_THEME` | `cart_reminder` | Check the channel on the first live click |
| Map listing | `google` | `organic` | `map_listing` | `website_button`, `booking_button` | Keeps it in Organic Search while the campaign shows it apart |
| PDF, slides, app | `whitepaper`, `slides` | `referral` | `TITLE` | `page_4` | Opens with no referrer, so without tags it is Direct |
| Event | `EVENT` | `offline` | `202612_event` | `badge_qr` | One code for each stand beats one for all |

## Campaign names
Pattern. `YYYYMM_goal_theme`, with a region at the end when needed.
- **Goal** from a closed list. `leads`, `sales`, `brand`, `retention`, `event`.
- **Theme** in two or three words. No version numbers, no names of people.
- **Always on** campaigns drop the date.
- **The same name on every channel**, so one filter shows the whole push.

## Source spellings
Keep one column for right and one for wrong in the sheet.
- `facebook`, not `fb`, `Facebook`, `facebook.com`, `meta`.
- `linkedin`, not `LinkedIn`, `lnkd`.
- `newsletter`, not the sending tool's name, which changes when the tool does.
- If ads spread over Facebook and Instagram, let the platform fill the source. Do not write `meta` for both. It is not on Google's list of social sites, so paid clicks land in Paid Other.
- `twitter` for paid posts on X, or a custom channel. `x` is not on the list either.

## The register
| Column | Why |
|---|---|
| Date, owner | Who to ask |
| Where used | Ad, mail, print run |
| Final address | The page after redirects |
| Five tags | Built by formula, never typed twice |
| Full link and short link | The one to copy |
| Tested on | Date and device |
| Ends on | When it can be cleaned up |

Lists on source, medium and goal, so a wrong word cannot be entered.

## Cleaning up old spellings
Collected data does not change. Four ways to live with it.
1. A custom channel group with rules that catch every old spelling. It applies to history in reports that use it.
2. A lookup in the raw export or the dashboard, one row for each wrong spelling.
3. A note on the chart at the date the new convention began.
4. Fix live links in this order. Paid ads, automated mail, profile links, mail templates, partners.
