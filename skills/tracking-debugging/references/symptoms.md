# Symptoms, tests and fixes

Find the symptom, run the tests in order, stop at the first that fails. Each test names the result that proves the cause.

## An event never arrives
1. **Is the push there.** Type `dataLayer` in the console after the action. No push means the site's code, not the container.
2. **Does the name match exactly.** `generate_lead` and `Generate_Lead` do not match. A trailing space does not either. Copy the name from the push into the trigger.
3. **Did the push happen before the container loaded, by replacing the array.** Look for `dataLayer = [` in page code after the snippet. It wipes the container's listener. Fix with `window.dataLayer = window.dataLayer || []` and `push`.
4. **Which condition was false.** Open the tag in preview and read the red cross beside the condition.
5. **Is a blocking trigger or a paused state set.** Both show in preview.
6. **Was consent the reason.** Preview lists the tag as blocked by consent.
7. **Does a request leave.** Tag fired but no request points to a blocker, a security policy or a wrong ID.
8. **Does the page leave too fast.** A link click event followed at once by navigation can be cut off. Check with the log preserved.

## An event arrives twice
1. **Same moment, two tags.** Preview shows two tags fired on one event. Remove one.
2. **Same moment, one tag in the container.** The second copy is outside it, in a plugin, theme or app. Search the page source for the measurement ID and for `gtag(`.
3. **Two pushes.** The console shows two. The form handler is bound twice, or both the plugin and custom code push.
4. **Seconds apart.** Reload, redirect or a history change trigger. Read the page address of each request.
5. **Only one request, two in reports.** A create event rule inside GA4 copies it.
6. **Twice only for purchases, days apart.** The confirmation page was reopened from an email or a restored tab.

## Works in preview, missing for real visitors
1. **Is the version published.** Compare the version number in preview with the live one.
2. **Is it the right environment and container.** The live page source must hold the same container ID.
3. **Are you filtered out.** An active internal traffic filter hides your own visits.
4. **Does it need consent real visitors do not give.** Compare the share that accept with the share that arrives.
5. **Does the page come from a cache made before the change.** Purge and view source in a clean profile.
6. **Does an optimisation plugin delay scripts until interaction.** Preview often bypasses it.

## A parameter shows (not set)
1. **Is it in the request.** Look for `ep.` or `epn.` with its name. Missing means the container or the site.
2. **Is a custom dimension registered** with the same spelling and event scope.
3. **When was it registered.** Earlier rows stay empty.
4. **Is the report mixing events.** A lead parameter is naturally empty on page views. Filter to the event before calling it a fault.
5. **Is the value read too early.** The variable shows a value on a later event in preview but not on this one. Push it with the event.
6. **Is the key nested.** `ecommerce.currency` is not `currency`.

## The session restarts in the middle
1. **Does `_gl` appear** on the first address at the new domain. No means the domain is not on the list or the link is built by script.
2. **Does it survive.** A redirect on arrival can drop the query string.
3. **Is it a form post.** A form that submits to another domain needs its own decoration.
4. **Do `cid` and `sid` match** on both sides. The script reports a change.
5. **Did the visitor leave for payment and come back.** The referrer becomes the provider. Add it to unwanted referrals.
6. **Is the journey inside an embedded frame.** The frame is another site with its own storage. Send messages from the frame to the parent page and track there.

## Data stopped on one day
1. **Which day and hour.** Use the hourly view. A clean cut at an hour is a release.
2. **What was released.** Site deploy, container version, banner, plugin update, host move, security header.
3. **Is it every page.** One template points to the theme. All points to the snippet, the banner or the policy.
4. **Is it every browser.** One browser points to script support or a blocking feature.
5. **Is billing or quota involved.** That stops the raw export, not the interface.

## Purchase value is zero, doubled or strange
1. **Zero.** Value sent as text with a symbol, or the variable is empty at that moment.
2. **A hundred times too high or low.** The platform sends minor units, such as cents. Divide at the source.
3. **Doubled.** Two purchases with one id, or value times quantity taken twice.
4. **Off by a steady percent.** Tax, shipping or discount on one side.
5. **Wrong on some orders only.** Another currency, or a decimal comma read as a thousands mark.

## Traffic in the wrong channel
1. **Read the first request of the visit.** `dl` holds the tags, `dr` the referrer. If the tags are missing there, the redirect dropped them.
2. **Tags present, still Unassigned.** The medium is not one GA4 maps. Use the lint script in `utm-tracking`.
3. **Paid visits in organic.** The click id is stripped by a redirect or a cookie wall reload.
4. **Your own site as source.** A page without the tag sits between two that have it.

## Two reports disagree
1. **Scope.** First user source, session source and event source are three different questions.
2. **Metric.** Total users, active users and new users are different counts.
3. **Report type.** Explorations can be sampled or limited by retention.
4. **Threshold.** Rows withheld on small numbers change totals.
5. **Time.** The last two days have not settled.
