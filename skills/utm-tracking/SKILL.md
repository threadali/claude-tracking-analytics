---
name: utm-tracking
description: Create a UTM naming convention, build campaign URLs and check a list of tagged links for mistakes that split or lose traffic in GA4, with a script that builds one link or lints a whole file and shows the GA4 channel each link will most likely land in. Use when asked for UTM parameters, a UTM builder or campaign URL, a UTM naming convention or taxonomy, how to tag email, social, QR code, influencer or ad links, why campaigns show as Unassigned, direct or (not set) in GA4, how to clean up messy source and medium values, or whether a link should have UTMs at all. Use it whenever tagged links are shared for checking, even when the mistakes look easy to spot, because it runs the lint script.
metadata:
  version: 1.1.0
---

# UTM tracking

UTM tags are typed by many hands and read by one report. One capital letter makes a second row, one wrong medium sends a campaign to Unassigned, and nobody notices until the monthly numbers are split in three. This skill sets one convention and checks links before they go out.

**Source.** By Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules (never break)
- **Suggest, then change with a yes.** Live ad links often go back into review when edited, and links in running mails affect people today.
- **Ask first**
  - Editing the address of any live ad or automated mail.
  - Changing an existing convention that reports or a finance import depend on.
  - Turning auto tagging off anywhere.
- **Never**
  - Put a name, email, phone, customer number or anything that points to a person in a tag.
  - Tag links between pages of the same site.
  - Claim which channel a link landed in before a real click was seen in GA4.
  - Rewrite a partner's or publisher's link without asking.
- **Where facts come from.** The live click seen in GA4, the ad account's own address fields, the link register, then what the team remembers. If the register and the live ad differ, the live ad is what visitors use.

## 0. Start
1. The channels that send traffic. Email, social, paid, partners, print, messaging.
2. Who creates links and with what. A sheet, a tool, by hand.
3. How source and medium look in GA4 today. The messy rows, the Unassigned share.
4. Which ad platforms tag links by themselves.

| Asked for | Do |
|---|---|
| One link | Build it, show the channel, done. No convention lecture |
| A batch to check | Lint, fix, return both lists |
| A convention | Whole method, one page, then the register |
| Campaigns in Unassigned | Export source and medium pairs behind it, lint, trace each to its owner |
| A cleanup | Count spellings, choose the keeper by volume, fix live links in order |
| Should this link be tagged | The table below, one line of reason |

**Tag it or not**

| Link | Tag |
|---|---|
| Mail, message, app, PDF, print, QR | Yes. They arrive with no referrer |
| Paid social, affiliates, sponsored content | Yes |
| Google Ads with auto tagging | No, unless another tool needs it |
| Organic social | Yes for your own posts |
| Other sites linking freely | No |
| Inside your own site or app web views of it | Never |
| Links in structured data, canonical tags or the sitemap | Never |

## The method
1. **Export what exists.** Session source, medium and campaign for 90 days, with sessions and key events.
2. **Count the damage.** Pairs that differ only by capitals, spaces or hyphens. Share in Unassigned. Paid visits outside a paid channel.
3. **Write the convention on one page.** Allowed mediums, source spellings, campaign pattern, owner.
4. **Use a medium GA4 understands**, or give the new one a custom channel on the same day.
5. **Fill in each channel** from `references/channels.md`, which has a ready row for 23 kinds of link.
6. **Build links with the script or a sheet**, never by typing.
7. **Lint every batch** before it goes out.
8. **Click each kind once**, on a phone, through every redirect. Read the final address. The tags must still be there.
9. **Check in GA4.** Realtime for the click, the reports next day for the channel.
10. **Keep the register** and review Unassigned monthly.

For an audit, work through `references/checks.md`. It holds 78 checks with fault and fix, a one hour audit plan, how to use platform name fields and own redirects, and a page to hand to the team.

## The parameters
| Parameter | Answers | Example | Needed |
|---|---|---|---|
| `utm_source` | Where the click came from | `newsletter` | Always |
| `utm_medium` | What kind of channel | `email` | Always |
| `utm_campaign` | Which push | `202612_leads_winter_offer` | Always |
| `utm_content` | Which link or creative | `hero_button` | When there is more than one link |
| `utm_term` | Which keyword or audience | `bookkeeping_software` | Paid search without auto tagging |
| `utm_id` | The campaign's id for cost import | `c_1042` | When ad cost is imported |

## Mediums GA4 understands
| Medium | Use for | Lands in |
|---|---|---|
| `cpc` | Paid search clicks | Paid Search |
| `paid_social` | Paid ads on social sites | Paid Social when the source is on Google's list of social sites, else Paid Other |
| `social` | Organic posts and profile links | Organic Social |
| `email` | Newsletters and automated email | Email |
| `affiliate` | Affiliate partners | Affiliates |
| `referral` | Partner sites and guest posts | Referral |
| `display` | Banner ads | Display |
| `sms` | Text messages | SMS |
| `audio` | Podcast ads | Audio |

Mediums and sources were read against Google's channel page and its source list on 26 December 2026. `facebook`, `fb`, `instagram`, `ig`, `linkedin`, `tiktok`, `pinterest`, `reddit`, `snapchat`, `quora`, `twitter` and `whatsapp` are on the list. `x`, `threads`, `telegram`, `bluesky` and `meta` are not.

Anything else, such as `qr`, `offline` or `influencer` with an unknown source, lands in Unassigned unless a custom channel group gives it a home. That is fine when planned and a mess when not.

## The script
Run it from the skill's folder. A sample file of links is in `assets/sample-links.csv`.

```
$ python scripts/utm.py build --url "https://example.com/spring?ref=1#top" --source Newsletter --medium email --campaign "Spring Sale 2026" --content hero_button
Tagged URL        https://example.com/spring?ref=1&utm_source=newsletter&utm_medium=email&utm_campaign=spring_sale_2026&utm_content=hero_button#top
Source and medium newsletter / email
Likely channel    Email
Note              utm_source changed from 'Newsletter' to 'newsletter'. Lowercase, no spaces.
Note              utm_campaign changed from 'Spring Sale 2026' to 'spring_sale_2026'. Lowercase, no spaces.
```

```
$ python scripts/utm.py lint assets/sample-links.csv
Level  Line  Finding
WARN      2  utm_source=Facebook has capital letters. GA4 treats it as a different value from facebook.
WARN      3  utm_medium=Paid Social has capital letters. GA4 treats it as a different value from paid social.
WARN      3  utm_medium='Paid Social' has a space. Use an underscore.
WARN      4  Medium 'guest_post' with source 'partner_blog' will most likely land in Unassigned.
ERROR     5  UTM on a link inside your own site. It overwrites the real source of the visit.
ERROR     6  utm_souce is not a UTM parameter GA4 reads. Check the spelling.
ERROR     6  utm_source is missing.
ERROR     7  UTM parameters sit after the # sign. GA4 does not read them there.
WARN    all  utm_campaign is written 2 ways, spring-sale, spring_sale. Pick one.
WARN    all  utm_medium is written 2 ways, Paid Social, paid_social. Pick one.
WARN    all  utm_source is written 2 ways, Facebook, facebook. Pick one.

Links checked         7
Links with a problem  6
Errors and warnings   4 and 7
Verdict               Fix the errors before these links go out.
```

Use `python3` where `python` is not found. The lint file is one URL on each line, or a CSV with a `url` column. Add a `found_on` column with the page that carries each link and it also catches tags on links inside your own site.

For a few links pasted into the chat, skip the file.

```
python scripts/utm.py lint --url "https://example.com/sale?utm_source=Facebook&utm_medium=email&utm_campaign=sale"
```

The script cannot follow a redirect, see a live ad or know your brand's spellings. Read the list for these yourself.
- The page behind the link still exists and is the right one.
- The campaign name means something to a person six months from now.
- Two different links do not share all five tags.
- `utm_content` says where the link sits, not what the copy says.
- The question mark appears once. A second one hides everything after it.

## Checks on a finished link
- [ ] Opens the right page with status 200.
- [ ] Tags stand before any `#`.
- [ ] Source, medium and campaign present, lowercase, from the list.
- [ ] No spaces, no `%20`, no accents, no trailing underscore.
- [ ] Survives the shortener, the mail tool's click tracking and the site's own redirect.
- [ ] Survives the cookie banner's reload, if there is one.
- [ ] Holds nothing about a person.
- [ ] Noted in the register.

## Where not to use UTMs
- **Links inside your own site.** A tagged banner on the homepage overwrites the real source of the visit. Track internal promotions with an event.
- **Google Ads with auto tagging on.** Leave auto tagging on. Add UTMs only as a fallback and keep them in agreement with the campaign.
- **Organic search and plain referrals.** GA4 reads these without help.
- **Anything with personal data.** No emails, names or customer ids in a tag. The address is stored and shared.

## Places a careless pass misses
- The mail tool's setting that adds its own tags on top of yours.
- An ad platform's account level template that overwrites the ad's.
- Carousel cards, sitelinks and app buttons with separate addresses.
- The logo and footer links in mail templates.
- The preview text's "view in browser" page.
- The link page behind a profile.
- Forwarded and saved links. A tagged link copied from the address bar and shared keeps crediting the first campaign.
- Search engines finding tagged pages. The canonical should point to the clean address.
- Old print still being scanned.
- `utm_medium=cpc` on social ads. Check how the property files that pair before keeping it.

## Trace an odd row in GA4
| Row | Likely source | Do |
|---|---|---|
| `(not set)` in campaign | Source and medium tagged, campaign left out | Find the template |
| `(direct) / (none)` jump after a mail | Tags lost in the mail tool's redirect | Click a real copy of the mail |
| Unassigned | A medium GA4 has no rule for, or medium missing | Lint the pair |
| Your own domain | Internal links or untagged pages | `tracking-debugging` |
| A `{{` or `{` in the name | The platform's name field did not fill in | Fix the field's spelling, test live |
| Two rows, one with `+` or `%20` | Typed names with spaces | Closed list |

## Judge the tagging
Say in words which lines hold and what each gap does to the reports. A tag with personal data fails the whole set until it is gone.

| Part | Holds when |
|---|---|
| Coverage | Every link in the "yes" rows carries tags |
| Consistency | No spelling twins in the last 28 days |
| Channels | Unassigned under about 2 percent |
| Survival | Every kind clicked through its redirects |
| Control | One page convention, register, one owner |

## Fix order
- **Quick.** Turn off double tagging, remove internal tags, correct capitals in templates.
- **Small.** Mail templates, profile links, register with closed lists.
- **Medium.** Ad templates for each platform, custom channel group.
- **Needs approval.** Live ad edits, reprints, changing the names a cost import uses.

The method and proof for each fix, and the plan for moving to a new convention, are in `references/checks.md`.

## Illustration, one push on four channels
Suppose a made up music service promotes its year end recap in mail, on Instagram, on posters and with a podcast host. The links are made up as well.

| Link | source | medium | campaign | content |
|---|---|---|---|---|
| Mail button | `newsletter` | `email` | `202612_brand_recap` | `hero_button` |
| Instagram ad | `instagram` | `paid_social` | `202612_brand_recap` | `video_a` |
| Poster code | `poster` | `qr` | `202612_brand_recap` | `metro_station` |
| Podcast | `SHOW` | `audio` | `202612_brand_recap` | `midroll` |

One campaign name gives the whole push in one filter. `qr` needs a custom channel, or the posters land in Unassigned.

## Confirm with the owner, only when it changes the work
- **Which spelling to keep.** Recommend the one with the most sessions, in lowercase.
- **May live ads be edited.** Recommend at the next creative change instead, unless the split hides real money.
- **Where do QR and chat belong.** Recommend a custom channel.

## Rules that matter
- Lowercase everything. GA4 shows `Email` and `email` as two rows, though both land in the same channel.
- Underscores between words, no spaces.
- Tags describe the link, not the person. `utm_content=hero_button`, not the subscriber's name.
- Old data cannot be retagged. Fix the convention going forward and group old spellings in the report.
- Redirects and link shorteners must pass the tags through. Test one click before a send.

## Output format
Convention, link list and actions are tables. Findings are bullets with the exact tag.
1. **Answer.** How much traffic is split or lost, or the built link.
2. **Convention** on one page.
3. **Links** with their likely channel.
4. **Lint output** and corrected links beside the originals.
5. **Odd rows traced**, with the owner of each.
6. **Actions.** Number, action, who, effort, sessions affected.
7. **Launch check.** What to click and where to look.
8. **Still open.**

When a source is missing, print it. `skipped: GA4 export, not supplied. Spelling twins counted from the link list only.`

## Done means
The lint shows no error, one link of each kind was clicked and seen in GA4 in the expected channel, and the convention has an owner.

## Related skills
- Custom channels. `ga4-setup`, or `ai-traffic-tracking` for assistants.
- Clean channels, now compare them. `attribution-analysis`.
- Offline and lead ids. `conversion-tracking`.
- Tags present in the first request and still lost. `tracking-debugging`.

## Limits
The channel shown by the script is a likely match worked out from Google's published channel rules and a short list of well known sites. GA4 uses a longer list, so confirm the first tagged visit in the real property. The script checks the links you give it. It does not crawl a site.
