# Link tagging checks

`scripts/utm.py lint` reads the text of a link. These lines cover what it cannot see. The click, the tools that change links, the reports and the people. Record each id as `pass`, `fail`, `na` or `unchecked`, with the link, the place it was found and the row seen in GA4.

## Contents
Convention N1 to N8. Building B1 to B8. Email E1 to E8. Paid P1 to P10. Social and creators S1 to S7. Print, messages and files O1 to O8. Partners A1 to A5. The landing R1 to R9. In GA4 G1 to G9. Control C1 to C6. By business. Auditing an account in one hour. Platform name fields. Redirects you control. Fix methods. Moving to a new convention. One page to hand to the team.

## Convention
- [ ] **N1. It fits on one page.** Fault, a long document nobody opens. Fix, mediums, sources, campaign pattern, three examples, an owner.
- [ ] **N2. The list of mediums is closed.** Fault, `Email`, `e_mail`, `mail` and `newsletter` as mediums. Fix, one word for each kind.
- [ ] **N3. Source is a place, medium is a kind.** Fault, `utm_source=cpc` or `utm_medium=facebook`. Fix, swap them, in templates first.
- [ ] **N4. Campaign names sort by date and say the goal.** Fault, `test2_final`. Fix, the pattern in the channels file.
- [ ] **N5. Campaign names do not hold the channel.** Fault, `spring_email` and `spring_fb`, so the push cannot be read as one. Fix, `spring`, since medium holds the rest.
- [ ] **N6. Words with two spellings are settled.** Fault, `black_friday` and `blackfriday`. Fix, a short list of fixed words.
- [ ] **N7. It is written for the language of every team.** Fault, accents and local words break into codes. Fix, plain letters and one shared language.
- [ ] **N8. It says what not to tag.** Fault, internal banners. Fix, copy the "never" rows from the skill.

## Building
- [ ] **B1. Links come from one builder.** Fault, five people type. Fix, the script or a sheet with closed lists.
- [ ] **B2. The base address is the final one.** Open it untagged first. Fault, it redirects. Fix, use where it ends.
- [ ] **B3. An address that already has a question mark is joined with `&`.** Fault, two question marks. Fix, the script does it.
- [ ] **B4. The part after `#` is last.** Fault, tags after it. Fix, move them.
- [ ] **B5. Each link in one message can be told apart.** Fault, five links, one `utm_content`. Fix, name the place, such as `header_logo`.
- [ ] **B6. Nothing about a person is in it.** Fault, a merge field in the address. Fix, remove it from the template and from past sends if the tool allows.
- [ ] **B7. Nothing secret is in it.** Visitors can read tags. Fault, `utm_campaign=low_value_customers`. Fix, a neutral code.
- [ ] **B8. The text people see is not the raw link.** Fault, a long tagged address pasted in a post. Fix, a button, or a short link you own.

## Email
- [ ] **E1. One thing adds tags, the tool or you.** Fault, two sets. Fix, turn one off for all templates.
- [ ] **E2. Automated mails are included.** Welcome, cart, review request, win back. Fault, only newsletters are tagged. Fix, open each flow.
- [ ] **E3. Order and account mails are considered.** Fault, a tracking link restarts the source for a buyer. Fix, tag as `transactional` and leave them out of campaign reports, or leave them untagged by decision.
- [ ] **E4. Every link in the template is covered.** Logo, menu, footer, social icons, "view in browser". Fault, only the main button. Fix, set it in the template.
- [ ] **E5. The tool's click redirect keeps the tags.** Send yourself a real copy, not a preview. Fault, gone. Fix, the tool's setting or support.
- [ ] **E6. The tool's tracking domain works.** Fault, an expired certificate shows a warning. Fix, renew it, set a reminder.
- [ ] **E7. Links that open the app are tested with and without the app.** Fault, the app opens and the tags are dropped. Fix, pass them on inside the app.
- [ ] **E8. Sales people's mail has a rule.** Fault, all their visits are Direct. Fix, tags in their signature and calendar links.

## Paid
- [ ] **P1. Auto tagging is on where it exists.** Fault, off since a past agency. Fix, on, with a yes, then a test click.
- [ ] **P2. Manual tags do not fight it.** Fault, `utm_medium=ppc` on Google Ads links. Fix, remove, or make it agree.
- [ ] **P3. Tags are set at the highest level that fits.** Account or campaign, not each ad. Fault, new ads go out without. Fix, one template.
- [ ] **P4. Lower levels do not override it by accident.** Fault, one ad has an old template of its own. Fix, export the ads and sort by that column.
- [ ] **P5. Name fields fill in.** Click a live ad. Fault, `{{campaign.name}}` arrives as written. Fix, the exact spelling from the platform's help.
- [ ] **P6. Names in the platform follow the convention.** Fault, "Copy of Campaign 3 new". Fix, rename, knowing that some platforms fix the tag at first publish.
- [ ] **P7. Every address in the ad is covered.** Cards, sitelinks, catalogue items, buttons. Fault, only the main one. Fix, each format opened once.
- [ ] **P8. Imported campaigns were rechecked.** Fault, copied from one platform to another with the first one's source. Fix, replace on import.
- [ ] **P9. Paid social does not land in Organic Social.** Fault, `utm_medium=social` on ads. Fix, `paid_social`.
- [ ] **P10. Clicks and sessions are close, by campaign.** Fault, one campaign has clicks and no sessions. Fix, its address or its tags.

## Social and creators
- [ ] **S1. Your own posts are tagged.** Fault, some and not others. Fix, the scheduling tool's setting.
- [ ] **S2. The profile link is tagged.** Fault, plain, so app visitors look Direct. Fix, tag it, and the buttons on any link page.
- [ ] **S3. Boosted posts are known.** Fault, an organic tag on a paid reach. Fix, a separate ad with paid tags, or a note.
- [ ] **S4. Each creator has a source of their own.** Fault, `influencer` for all. Fix, the name of the account, if it is public.
- [ ] **S5. A code or a short path backs up the link.** Fault, viewers type the address and count as Direct. Fix, a path such as `/show`, which redirects with tags.
- [ ] **S6. Staff sharing has a rule.** Fault, they paste a link copied from an ad. Fix, a clean link in the message that asks them to share.
- [ ] **S7. Comments and replies use the same tags as posts.** Fault, plain links in replies bring most of the visits. Fix, a saved link.

## Print, messages and files
- [ ] **O1. Each print run points to an address you control.** Fault, a code made in a free tool that may end. Fix, your own redirect.
- [ ] **O2. The code was scanned from the final print.** Size, distance, light. Fault, it was tested on a screen only. Fix, a printed proof.
- [ ] **O3. Places can be told apart where someone will decide on it.** Fault, one code for forty shops. Fix, one for each, made from a list.
- [ ] **O4. PDF and slide links are tagged.** Fault, plain. Fix, in the source file, so the next export has them.
- [ ] **O5. Text messages use a short link that keeps tags.** Fault, the shortener drops them. Fix, test, or change it.
- [ ] **O6. Chat has one home.** Fault, `sms`, `social` and `chat` in use for one app. Fix, one medium and a channel for it.
- [ ] **O7. Push messages are tagged.** Fault, Direct jumps after each send. Fix, the push tool's address field.
- [ ] **O8. App store and desktop app links are tagged.** Fault, "help" inside your software opens as Direct. Fix, tag as the app's name.

## Partners
- [ ] **A1. Partners get a finished link.** Fault, asked to add tags themselves. Fix, send it ready to paste.
- [ ] **A2. The network's redirect keeps them.** Fault, dropped. Fix, set them in the network's address field.
- [ ] **A3. Commission does not rest on UTM alone.** Anyone can edit them. Fault, paid by GA4 source. Fix, the network's own id or a code.
- [ ] **A4. Partner pages are looked at twice a year.** Fault, an old campaign's link still live. Fix, send a new one.
- [ ] **A5. The search value of plain links is respected.** Fault, asking an editor to swap a clean link for a tagged one. Fix, leave it. Referral already shows it.

## The landing
- [ ] **R1. The page returns 200.** Fault, a removed page. Fix, before the send.
- [ ] **R2. Tags are in the address bar when the page is ready.** Fault, removed by a redirect. Http to https, no www to www, language, trailing slash, phone site. Fix, link to the final form, then repair the rule.
- [ ] **R3. They are in the first `page_view`.** Read `dl` in the request. Fault, a script tidied the address first. Fix, tidy after the tag has run.
- [ ] **R4. They survive accept.** Fault, the banner reloads a clean address. Fix, `consent-mode`.
- [ ] **R5. The page cache does not split on them.** Fault, each tagged visit is a slow first load. Fix, the cache ignores marketing parameters.
- [ ] **R6. The canonical is the clean address.** Fault, tagged pages show in search. Fix, the canonical, not a block.
- [ ] **R7. Region redirects pass them on.** Fault, lost for visitors from one country. Fix, keep the query string.
- [ ] **R8. Forms save them if sales needs them.** Fault, read from the last page, where they are gone. Fix, keep them from landing, with consent.
- [ ] **R9. Unusual pages work with a query string.** Fault, a page that fails on any `?`. Fix, tell the developer.

## In GA4
- [ ] **G1. The test click shows in Realtime with its source.** Fault, Direct. Fix, R2 and R3.
- [ ] **G2. It sits in the expected channel the next day.** Fault, Unassigned. Fix, the medium, or a custom channel.
- [ ] **G3. Pairs of spellings are counted.** Export 90 days, lowercase, remove spaces and hyphens, group. Fault, one group with three members. Fix, find each writer.
- [ ] **G4. Unassigned is read row by row.** Fault, "it is only 3 percent", and it is one mail flow. Fix, trace each row over 1 percent.
- [ ] **G5. `(not set)` campaigns are traced.** Fault, a template without a campaign. Fix, that template.
- [ ] **G6. Your own domain is not a source.** Fault, internal tags or missing tags. Fix, `tracking-debugging`.
- [ ] **G7. Deep pages in Direct are read.** Fault, long addresses nobody types. Fix, find the untagged mail, file or app.
- [ ] **G8. The right scope is used.** Session source for visits, first user source for people. Fault, both used in one table. Fix, one, named.
- [ ] **G9. Cost import keys match.** Fault, cost and sessions on two rows. Fix, same source, medium and id on both.

## Control
- [ ] **C1. One person answers for the convention.** Fault, nobody. Fix, a name on the page.
- [ ] **C2. New staff and agencies get it on day one.** Fault, a new agency brings its own. Fix, put it in the brief.
- [ ] **C3. The register is where people make links.** Fault, filled in afterwards. Fix, the sheet that builds is the register.
- [ ] **C4. Unassigned is read monthly.** Fault, found at year end. Fix, a calendar entry.
- [ ] **C5. Dead campaigns are closed.** Fault, live links to an ended offer. Fix, redirect the page, keep the tag.
- [ ] **C6. Changes are dated.** Fault, a channel "falls" the day a name changed. Fix, a note on the chart.

## By business

| Business | Run first | The usual surprise |
|---|---|---|
| Online store | E1, E2, P7 | Cart mails and catalogue ads carry no tags |
| Lead generation | P1, R8, E8 | The CRM holds the last page's address, with no source |
| Publisher | S1, R6, O7 | Push and app visits all sit in Direct |
| Subscription software | E3, O8, S6 | Product mails and in app links reset the source |
| Shops and restaurants | O1, O3, G2 | One code on every table and no channel for it |
| Agency | N2, C2, P4 | Each account has its own words |
| Several countries | N7, R7, P6 | The region redirect drops the tags |

## Auditing an account in one hour
1. **Ten minutes.** Export session source and medium with sessions and key events, 90 days. Run G3 and G4.
2. **Ten minutes.** List who writes each odd row. A tool, a template, a person.
3. **Ten minutes.** Click one live link of each kind on a phone, read R2 and R3.
4. **Ten minutes.** Export ad addresses from each platform, run the lint, look at P4 and P7.
5. **Ten minutes.** Open two automated mails and the mail template, E1 to E4.
6. **Ten minutes.** Write the answer. Share of sessions split or lost, the three writers who cause most of it, the fix for each.

## Platform name fields
Ad platforms can fill tags with the campaign's own name or id. Copy the exact spelling from the platform's help page, since each writes it in its own way.
- Use the **id** in `utm_id` or `utm_content` as well as the name. Ids stay when names change.
- Clean the names first. Spaces and capitals travel into the tag.
- Test on a live ad. Do not trust a preview to fill the fields in.
- Note which platforms keep the name from the first publish even after a rename. Meta does, by its own developer page. Use the id field where names change.

## Redirects you control
A short path on your own domain is the safest carrier for print, audio and partners.
- `/show` sends people to the page with all tags. The path never changes, the target can.
- Use a temporary redirect, so browsers do not remember an old target.
- Keep the list in one place with owner, target and end date.
- When the campaign ends, point it to the nearest live page. Never let a printed address fail.

## Fix methods, smallest first
1. **Template spelling.** One edit in the mail tool or ad account. Proof, one live click.
2. **Double tagging.** Turn off the weaker side. Proof, one set in the address.
3. **Internal tags.** Remove, replace with a promotion event. Proof, search the source for `utm_`. Expect sessions to fall a little and channels to gain, so annotate.
4. **Redirect.** Pass the query string on. Proof, R2 for each entry form of the domain.
5. **Custom channel.** Rules that catch old and new spellings. Proof, Unassigned falls and no channel shrinks by surprise.
6. **Convention change.** See below.
7. **Needs approval.** Live ads, running mail flows, names used by a cost import or by sales reports.

## Moving to a new convention
1. Write a map, old value to new, for every pair in the last 90 days.
2. Pick a date, ideally the first of a month.
3. Change templates in this order. Paid, automated mail, newsletters, social tool, partners.
4. Add channel rules for the old spellings.
5. Run both for a month and read what still arrives in the old form. Each row has an owner. Ask.
6. Keep the map with the reports for as long as the old period is compared.

## One page to hand to the team
- Lowercase, underscores, no spaces.
- Source is where, medium is what kind, campaign is which push, content is which link.
- Pick from the list. If your word is not there, ask NAME.
- Build in the sheet. Never type.
- Never on our own pages. Never a person's name or email.
- Click it on your phone before it goes out.
